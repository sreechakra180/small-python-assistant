# Demo script: Small Assistant

Video: [DEMO_VIDEO.mp4](./DEMO_VIDEO.mp4) (48 s, Real Output)

| Time | On screen | Narration |
|---|---|---|
| 0:00-0:08 | Title card | One small assistant with three ways to talk to it: text, voice, or Messenger. |
| 0:08-0:15 | Architecture diagram | All three use the same answers. So a new skill has to be added only once. |
| 0:15-0:27 | Talk by text | It can calculate, tell the date and say hello. The calculator accepts only numbers and signs, so nobody can run code through it. |
| 0:27-0:38 | Test the Messenger part | This test plays the role of Messenger. A wrong check word is refused, and messages get the right reply. Nothing is sent to Facebook. |
| 0:38-0:47 | How to run and status | I tested the text mode and the webhook. The voice mode needs a microphone, so it is not tested yet. |

<!-- detailed-video:start -->
## Detailed video

Video: [DEMO_VIDEO_DETAILED.mp4](./DEMO_VIDEO_DETAILED.mp4) (3:01, 1080p)

| Time | On screen | Narration |
|---|---|---|
| 0:00 | Have a nice day, said the user | My assistant answered with the date, because it saw the word day. But when a message contains program code, it refuses to run it. |
| 0:07 | One brain, three ways to ask | Many first assistants mix everything: the microphone, the web page and the answers are in one file. |
| 0:14 | One brain, three ways to ask | Here, the answers live in one place, and every channel uses them. |
| 0:19 | What it can do | These are the main features. Time, date and safe calculations. Text and voice mode. |
| 0:26 | What it can do | Also: messenger webhook. Local webhook test. |
| 0:31 | Architecture | You type, you speak, or you write in Messenger. |
| 0:34 | Architecture | All of them ask the same function, and it gives the reply. |
| 0:39 | One run, step by step | Here is one run, step by step. Read text or speech. Find the matching skill. |
| 0:45 | One run, step by step | Then: send the reply. |
| 0:48 | How the code is organised | The code has 4 main parts: assistant, answers, webhook and test. |
| 0:53 | How the code is organised | The best place to start reading is the first one. Its job: text and voice. |
| 0:59 | Finding the topic | The rules are read from top to bottom. The first one that fits gives the answer. |
| 1:05 | Finding the topic | If nothing fits, the assistant says so, and explains what it can do. |
| 1:10 | A calculator without danger | Python has a function that calculates any text. But it also runs any code, so a stranger could use your computer. |
| 1:18 | A calculator without danger | This version looks at each part, and allows only numbers and four signs. Everything else is refused. |
| 1:25 | Five questions | The sum is right, and the piece of code is not executed. |
| 1:29 | Five questions | But a friendly wish gets the date, because of the word day. And a phone number is calculated. |
| 1:35 | The Messenger page | First, Facebook sends a secret word. Only the right one gets an answer. |
| 1:41 | The Messenger page | Then each message is answered, and sent back. |
| 1:44 | A test without Facebook | This script plays the role of Messenger. Nothing leaves the computer. A wrong word is refused. |
| 1:52 | A test without Facebook | And dividing by zero does not stop it. |
| 1:55 | Why a safe calculator matters | The short way is a single command, and a stranger could use it to delete your files. This function is a few lines longer, and cannot do that. |
| 2:04 | Design choices | Why is it built this way? One set of answers for every channel. |
| 2:09 | Design choices | Another choice: tokens come from the environment. |
| 2:13 | Size and tools | It is built with Python, Flask and SpeechRecognition. |
| 2:17 | Size and tools | In total, it has about 165 lines of code in 10 files. There are no automated tests yet. |
| 2:24 | What a reviewer should know | Real messages from Facebook carry a signature. The code does not check it, so anyone could send a false message. |
| 2:32 | What a reviewer should know | Debug mode is on, and the page is open to the whole network. Turn that off first. |
| 2:37 | What a reviewer should know | An old draft contains a key. Replace the key, and delete it from the file. |
| 2:43 | What a reviewer should know | I did not test the voice part. |
| 2:46 | Run it yourself | To run it yourself, there are three commands. You find them in the README. |
| 2:51 | Run it yourself | Its status today: completed, text and webhook tested. |
| 2:56 | Closing card | Next: ask for a clear calculation, and check the signature. |

<!-- detailed-video:end -->
