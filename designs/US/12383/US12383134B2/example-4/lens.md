# Pupil relay for a fundus scanner, 14 elements

- lens: US12383134B2/example-4
- source: US12383134B2
- example: Example 4, in text.md
- type: ophthalmic lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.4762
- wavelength_um: 0.5876
- reading: AI

## Description

An objective by Nikon from a patent on ophthalmic devices that scan the fundus of the eye. It images
the pupil of the scanner into the pupil of the eye. It has 14 elements and one aspheric surface.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 45 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.34893 | 5 | 1.7552 / 27.57 | element 1 |
| 2 | 33.2776 | 21.815 | 1.6228 / 57.1 | element 2 |
| 3 | -49.7487 | 0.5 | air |  |
| 4 | -386.18 | 5 | 1.7552 / 27.57 | element 3 |
| 5 | 36.34466 | 5.521 | air |  |
| 6 | 87.77264 | 13.353 | 1.62041 / 60.25 | element 4 |
| 7 | -50.9255 | 0.548 | air |  |
| 8 | 57.4878 | 9.271 | 1.48749 / 70.32 | element 5, asphere |
| 9 | infinity | 25 | air | plane without effect |
| 10 | infinity | 55 | air | plane without effect |
| 11 | 42.40217 | 11.666 | 1.48749 / 70.32 | element 6 |
| 12 | -24.0717 | 5 | 1.7552 / 27.57 | element 7 |
| 13 | -59.5375 | 0.5 | air |  |
| 14 | 14.13321 | 18.84 | 1.744 / 44.8 | element 8 |
| 15 | 8.65902 | 1.531 | air |  |
| 16 | -14.5189 | 24.664 | 1.79504 / 28.69 | element 9 |
| 17 | 43.25015 | 14.383 | 1.68893 / 31.16 | element 10 |
| 18 | -23.569 | 135.347 | air |  |
| 19 | infinity | 58.712 | air | plane without effect |
| 20 | 490.9155 | 24.76 | 1.62041 / 60.25 | element 11 |
| 21 | -176.971 | 0.5 | air |  |
| 22 | 92.26245 | 56.343 | 1.62041 / 60.25 | element 12 |
| 23 | -100.651 | 5 | 1.7552 / 27.57 | element 13 |
| 24 | 1170.956 | 0.5 | air |  |
| 25 | 39.79969 | 31.239 | 1.62041 / 60.25 | element 14 |
| 26 | 61.01281 | 25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 8 | 0 | -2.5207E-05 | 3.0418E-07 | -2.2241E-09 | 1.0231E-11 | -3.0965E-14 | 6.1327E-17 | -7.6047E-20 | 5.3451E-23 | -1.6247E-26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | eye pupil from the last surface, paraxial |  | 25 | mm | 1.2 | printed | lens table of Example 4 in text.md |
| m | magnification of the pupil, 1/2.1 |  | 0.4762 |  | 0.03 | printed | last table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent counts the scanning pupil as surface 1, so the numbers here are one lower.
- The system has no power as a whole: parallel light from the scanner reaches the eye as parallel
  light, turned about the pupil. The lens is given here as the relay from the scanning pupil to the
  pupil of the eye, which the table allows to check.
- The table was read by an AI from the text of the patent and traced before it was taken.
