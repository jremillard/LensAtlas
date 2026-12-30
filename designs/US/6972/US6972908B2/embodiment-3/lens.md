# Compact zoom lens for a small camera, 6 elements, 100 to 275 mm (scaled)

- lens: US6972908B2/embodiment-3
- source: US6972908B2
- example: Embodiment 3 in text.md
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
- Stop: surface 5.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the last thickness is the calculated paraxial focus. The notes give the printed
  distance.

| position | focal length | d4 | d10 | d14 |
|---|---|---|---|---|
| 1 | 100 | 147.47 | 37.2 | 10.49632 |
| 2 | 275 | 20.18 | 173.59 | 12.68701 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -230.3 | 14.84 | 1.51 / 56.3 | element 1, asphere |
| 2 | 69.8 | 21.59 | air | asphere |
| 3 | 104.8 | 31.04 | 1.81 / 39.6 | element 2 |
| 4 | 220 | d4 | air |  |
| 5 | infinity | -7.9 | air | stop |
| 6 | 59.5 | 39.32 | 1.57 / 58.6 | element 3, asphere |
| 7 | -122.3 | 3.86 | air | asphere |
| 8 | -572.2 | 28.92 | 1.86 / 32.4 | element 4 |
| 9 | 1926.3 | 29.88 | 1.86 / 23.8 | element 5 |
| 10 | 70.2 | d10 | air |  |
| 11 | 189.9 | 42.41 | 1.52 / 52.4 | element 6 |
| 12 | -259 | 19.28 | air |  |
| 13 | infinity | 9.64 | 1.52 / 64.2 | cover glass |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 6.9551E-07 | 4.8444E-07 | -6.305E-10 | -9.8964E-11 | 1.3688E-12 | -3.2318E-14 | 4.7604E-16 | -2.1231E-18 |
| 2 | 0 | -5.3888E-07 | 1.8159E-07 | 9.2717E-10 | 1.4389E-10 | -7.4494E-13 | -1.3405E-13 | 1.319E-15 | 1.8495E-18 |
| 6 | 0 | 0 | -9.6432E-08 | 0 | 3.8437E-10 | 0 | -1.24E-13 | 0 | 1.3914E-16 |
| 7 | 0 | 0 | 1.4972E-06 | 0 | 6.6766E-10 | 0 | -5.4311E-13 | 0 | 8.4485E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 5 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 275 | mm | 5 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the refractive indices with two decimals only. So the focal lengths come out 1.0
  to 1.3 % longer than printed and the image falls 0.8 to 3.0 mm behind the printed distance of 9.65
  mm (at this scale, for 100 mm focal length).
- The aspheric terms belong to the scaled lens. The sharpness on the axis shows this.
- The table was read by an AI from the text of the patent and traced before it was taken.
