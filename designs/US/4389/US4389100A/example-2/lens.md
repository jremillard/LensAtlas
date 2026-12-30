# Objective for a video disc, three lenses, NA 0.50

- lens: US4389100A/example-2
- source: US4389100A
- example: Example 2, in text.md
- type: optical disc lens or collimator
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.78
- reading: AI

## Description

Focuses an infrared laser through the plastic cover onto the tracks of a video disc. Three simple
lenses. By Asahi Kogaku (Pentax).

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is for light of 780 nm.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 4.5.
- Field: not given in the text.
- Image plane: the back of the disc cover, surface 8.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.892 | 1.28 | 1.74411 |  |
| 2 | 39.758 | 0.1 | air |  |
| 3 | 4.148 | 1.31 | 1.74411 |  |
| 4 | 22.199 | 0.3 | air |  |
| 5 | -9.93 | 1.88 | 1.86890 |  |
| 6 | -8.45 | 1.35 | air |  |
| 7 | infinity | 1.2 | 1.49 | cover of the disc |
| 8 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5 | mm | 0.02 | printed | table (F) |
| bf | distance from the last surface to the image |  | 0 | mm | 0.02 | printed | table: working distance 1.35 and cover 1.20 |
| f1 | focal length of surfaces 1 to 2 |  | 11.02 | mm | 0.03 | printed | table (F_1) |
| f2 | focal length of surfaces 3 to 4 |  | 6.65 | mm | 0.03 | printed | table (F_2) |
| f3 | focal length of surfaces 5 to 6 |  | 41.02 | mm | 0.03 | printed | table (F_3) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
