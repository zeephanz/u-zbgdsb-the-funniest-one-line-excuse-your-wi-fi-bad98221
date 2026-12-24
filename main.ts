import { mkdirSync, writeFileSync } from "node:fs";

// Draft candidates considered:
// - doorbell livestreaming nobody in 4K (clear, but a common smart-home angle)
// - smart fridge outbidding the call with a photo of expired milk
// - printer's never-used firmware update taking QoS priority
// Winner: DHCP lease renewal as eviction — the most router-native deadpan
// logic, with the landlord twist saved for the final words.
// Revision: cut the apologetic "Sorry," — flat eviction notice reads more
// deadpan, and the line lands tighter with the twist as the last image.
const line =
  "I renewed every DHCP lease in the house except your call's — nothing personal, I'm just a landlord with antennas.";

mkdirSync("/output", { recursive: true });
writeFileSync("/output/entry.txt", line + "\n");
console.log(line);
console.log(`chars: ${line.length}`);
