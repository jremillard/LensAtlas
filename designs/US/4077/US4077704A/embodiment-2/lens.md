# Video disc reading lens, five single glasses

- lens: US4077704A/embodiment-2
- source: US4077704A
- example: Embodiment 2, in text.md
- type: optical disc lens or collimator
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.0
- wavelength_um: 0.6328
- reading: AI

## Description

An early lens for reading the tiny pits of a video disc with a red helium-neon laser, by Olympus.
Five single glasses keep a large distance to the disc and a flat field. All lengths are for a focal
length of 1. From the patent "Reproducing objective for video disks".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is taken to be at 632.8 nm, the wavelength of the laser, see the notes. The Abbe
  number is that of the d line.
- The table is turned round here: the patent starts at the disc. All radii have the other sign.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 0.8 mm
  for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.8788 | 0.2232 | 1.61656 / 36.3 | patent surface 10 |
| 2 | 7.3497 | 0.0833 | air | patent surface 9 |
| 3 | 0.4192 | 0.3079 | 1.69426 / 30.1 | patent surface 8 |
| 4 | 0.2085 | 0.2681 | air | patent surface 7 |
| 5 | -0.2623 | 0.2789 | 1.69426 / 30.1 | patent surface 6 |
| 6 | -0.4062 | 0.1154 | air | patent surface 5 |
| 7 | 1.4074 | 0.1969 | 1.51463 / 64.2 | patent surface 4 |
| 8 | -0.8966 | 0.025 | air | patent surface 3 |
| 9 | 0.4723 | 0.2825 | 1.51463 / 64.2 | patent surface 2 |
| 10 | infinity | 0.175 | air | patent surface 1 |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | table |
| bf | working distance |  | 0.175 | mm | 0.007 | printed | table, l |
| f_third | focal length of the third lens, surfaces 5 and 6 |  | -5.131 | mm | 0.067 | printed | table |
| f_fourth | focal length of the fourth lens, surfaces 3 and 4 |  | -1.49 | mm | 0.009 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the patent prints r5 = 0.4002, also in the claim. With it the focal length of the third
  lens is -6.40 instead of -5.131. With 0.4062 (one digit changed) this focal length and that of the
  whole lens are right. The change is probable and not certain.
- The working distance l belongs to the side of the first surface of the patent, so the disc is on
  that side. The paraxial value of the table is 0.003 to 0.005 smaller than the printed one,
  probably because of a chosen best focus.
- The table is scaled to a focal length of 1 mm.
- The patent does not say for which color the indexes are. 1.51463 with the Abbe number 64.2 is BK7
  glass at 632.8 nm (1.5168 at the d line), and the text names 632.8 nm as the light of the player.
- The table was read by an AI from the text of the patent and traced before it was taken.
