# Pupil relay for a fundus scanner, 13 elements

- lens: US12383134B2/example-1
- source: US12383134B2
- example: Example 1, in text.md
- type: ophthalmic lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.4762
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

- Object at a distance of 46.955 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -42.7608 | 8.707 | 1.74077 / 27.74 | element 1 |
| 2 | -30.7098 | 8.932 | air |  |
| 3 | -224.721 | 5.304 | 1.7552 / 27.57 | element 2 |
| 4 | 36.51584 | 24.84 | 1.51823 / 58.82 | element 3 |
| 5 | -49.1996 | 0.5 | air |  |
| 6 | infinity | 0 | air | plane without effect |
| 7 | 52.47307 | 31.323 | 1.744 / 44.8 | element 4 |
| 8 | -45.2337 | 5.073 | 1.69895 / 30.13 | element 5 |
| 9 | 78.21317 | 25 | air |  |
| 10 | infinity | 66.256 | air | plane without effect |
| 11 | 17.57037 | 12.698 | 1.744 / 44.8 | element 6 |
| 12 | -20.7392 | 5.447 | 1.7552 / 27.57 | element 7 |
| 13 | 7.885318 | 2.866 | air |  |
| 14 | infinity | 5 | air | plane without effect |
| 15 | 14.05853 | 13.432 | 1.7552 / 27.57 | element 8 |
| 16 | 17.06274 | 1.361 | air |  |
| 17 | -24.7894 | 7.511 | 1.7495 / 35.25 | element 9 |
| 18 | -14.3036 | 159.92 | air |  |
| 19 | infinity | 45 | air | plane without effect |
| 20 | 474.8512 | 26.06 | 1.62041 / 60.25 | element 10 |
| 21 | -118.393 | 0.5 | air |  |
| 22 | 81.6612 | 43.103 | 1.62041 / 60.25 | element 11 |
| 23 | -83.0378 | 5 | 1.80518 / 25.45 | element 12 |
| 24 | 573.9011 | 0.5 | air |  |
| 25 | 36.91632 | 23.703 | 1.744 / 44.8 | element 13 |
| 26 | 61.01281 | 25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | eye pupil from the last surface, paraxial |  | 25 | mm | 1.2 | printed | lens table of Example 1 in text.md |
| m | magnification of the pupil, 1/2.1 |  | 0.4762 |  | 0.03 | printed | last table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent counts the scanning pupil as surface 1, so the numbers here are one lower.
- The system has no power as a whole: parallel light from the scanner reaches the eye as parallel
  light, turned about the pupil. The lens is given here as the relay from the scanning pupil to the
  pupil of the eye, which the table allows to check.
- The table was read by an AI from the text of the patent and traced before it was taken.
