/**
 * MoToken AI - JavaScript Streaming Example
 */

import OpenAI from 'openai';

const client = new OpenAI({
  apiKey: 'sk-your-motoken-key',
  baseURL: 'https://api.motoken.top/v1',
});

async function main() {
  const stream = await client.chat.completions.create({
    model: 'deepseek-v3.2',
    messages: [{ role: 'user', content: 'Explain async/await in JavaScript' }],
    stream: true,
  });

  process.stdout.write('Streaming: ');
  for await (const chunk of stream) {
    const content = chunk.choices[0]?.delta?.content || '';
    process.stdout.write(content);
  }
  console.log('\n\nDone!');
}

main().catch(console.error);
