# Pupil relay for a fundus scanner, 13 elements

- lens: US12383134B2/example-3
- source: US12383134B2
- example: Example 3, in text.md
- type: ophthalmic lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.4545
- wavelength_um: 0.5876
- reading: AI

## Description

An objective by Nikon from a patent on ophthalmic devices that scan the fundus of the eye. It images
the pupil of the scanner into the pupil of the eye. It has 13 elements.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 45 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -42.4275 | 8.993 | 1.7 / 48.1 | element 1 |
| 2 | -29.6815 | 10.321 | air |  |
| 3 | -145.84 | 5 | 1.79504 / 28.69 | element 2 |
| 4 | 39.26125 | 23.733 | 1.57957 / 53.74 | element 3 |
| 5 | -51.579 | 1.575 | air |  |
| 6 | 77.20313 | 30.604 | 1.744 / 44.8 | element 4 |
| 7 | -35.9779 | 5 | 1.69895 / 30.13 | element 5 |
| 8 | -36628.8 | 30 | air |  |
| 9 | infinity | 54 | air | plane without effect |
| 10 | 18.21663 | 9.908 | 1.834 / 37.18 | element 6 |
| 11 | -18.5816 | 15.403 | 1.84666 / 23.8 | element 7 |
| 12 | 14.15261 | 1.457 | air |  |
| 13 | -6.90368 | 5.526 | 1.902 / 25.26 | element 8 |
| 14 | -8.39297 | 18.701 | air |  |
| 15 | -44.3231 | 25.181 | 1.7432 / 49.26 | element 9 |
| 16 | -41.3408 | 122.844 | air |  |
| 17 | infinity | 54.728 | air | plane without effect |
| 18 | 299.3385 | 23.025 | 1.696797 / 55.53 | element 10 |
| 19 | -224.23 | 0.5 | air |  |
| 20 | 84.28155 | 51.896 | 1.696797 / 55.53 | element 11 |
| 21 | -102.322 | 5 | 1.84666 / 23.8 | element 12 |
| 22 | 192.8745 | 0.5 | air |  |
| 23 | 40.93564 | 26.098 | 1.883 / 40.66 | element 13 |
| 24 | 61.01281 | 25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | eye pupil from the last surface, paraxial |  | 25 | mm | 1.2 | printed | lens table of Example 3 in text.md |
| m | magnification of the pupil, 1/2.2 |  | 0.4545 |  | 0.03 | printed | last table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent counts the scanning pupil as surface 1, so the numbers here are one lower.
- The system has no power as a whole: parallel light from the scanner reaches the eye as parallel
  light, turned about the pupil. The lens is given here as the relay from the scanning pupil to the
  pupil of the eye, which the table allows to check.
- The table was read by an AI from the text of the patent and traced before it was taken.
