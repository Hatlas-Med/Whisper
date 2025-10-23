import OpenAI from "openai"
import fs from "fs"
import dotenv from "dotenv"

dotenv.config()

const openai = new OpenAI({
    apiKey: process.env.OPENAI_API_KEY
})

async function transcreverAudio(){
    try{
        const response = await openai.audio.transcriptions.create({
            file: fs.createReadStream("Roupa Nova - Whisky a Go-Go.mp3"),
            model: "whisper-1"
        })

        console.log("Transcrição: ")
        console.log(response.text)

        const transcricao = response.text
        fs.writeFileSync("transcricao.txt", transcricao, "utf8")
    }catch(error){
        console.error("Erro na transcrição: ", error)
    }
}

transcreverAudio()