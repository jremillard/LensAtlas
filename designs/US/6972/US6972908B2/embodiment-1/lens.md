# Compact zoom lens for a small camera, 6 elements, 100 to 275 mm (scaled)

- lens: US6972908B2/embodiment-1
- source: US6972908B2
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 100 to 275
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fujinon Corporation from the patent "Three-group zoom lens including cemented lens
component". It has 6 elements and 4 aspheric surfaces. The focal length is 100 to 275 mm. The table
gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent uses K for 1 + K; its K is reduced by 1 here.
- All lengths are given for a shortest focal length of 100, as in the patent.

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the last thickness is the calculated paraxial focus. The notes give the printed
  distance.

| position | focal length | d4 | d10 | d14 |
|---|---|---|---|---|
| 1 | 100 | 154.66 | 40.82 | 38.15001 |
| 2 | 275 | 11.54 | 194.1 | 40.39421 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5892.7 | 13.61 | 1.73 / 37.9 | element 1 |
| 2 | 94 | 15.01 | air |  |
| 3 | 105.9 | 27.21 | 1.86 / 23.8 | element 2 |
| 4 | 173.6 | d4 | air |  |
| 5 | 130.1 | 22.61 | 1.52 / 58.9 | element 3, asphere |
| 6 | -195 | 0 | air | asphere |
| 7 | infinity | 5.6 | air | stop |
| 8 | 85 | 28.01 | 1.84 / 37.1 | element 4 |
| 9 | 560.2 | 15.01 | 1.86 / 23.8 | element 5 |
| 10 | 55.9 | d10 | air |  |
| 11 | 736.5 | 61.22 | 1.51 / 56.3 | element 6, asphere |
| 12 | -110 | 10.6 | air | asphere |
| 13 | infinity | 10 | 1.52 / 64.2 | cover glass |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -1.3896 | 7.4542E-08 | -1.8349E-13 | -7.5405E-21 | -2.6398E-28 |
| 6 | -0.6642 | 1.2849E-07 | 1.924E-13 | 7.0744E-21 | 2.0011E-28 |
| 11 | -1.5598 | 5.4511E-08 | 3.42E-14 | -2.6211E-21 | -2.8319E-27 |
| 12 | -4.9972 | 1.511E-08 | 5.5196E-15 | 5.0733E-21 | 1.6223E-27 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 5 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 275 | mm | 5 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the refractive indices with two decimals only. So the focal lengths come out 0.5
  to 1.2 % longer than printed and the image falls 1.1 to 3.4 mm behind the printed distance of
  37.02 mm (at this scale, for 100 mm focal length).
- The aspheric terms belong to the scaled lens. The sharpness on the axis shows this.
- The table was read by an AI from the text of the patent and traced before it was taken.
