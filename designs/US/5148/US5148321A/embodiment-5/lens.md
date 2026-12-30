# Zoom lens, 9 elements, 38 to 90 mm, f/4 to 7.44

- lens: US5148321A/embodiment-5
- source: US5148321A
- example: Embodiment 5 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38 to 90
- f_number: 4 to 7.44
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system". It has 9
elements and 2 aspheric surfaces. The focal length is 38 to 90 mm at f/4 to 7.44. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d3 | d12 | d17 |
|---|---|---|---|---|---|
| 1 | 38 | 4 | 4.693 | 12.101 | 9.034283 |
| 2 | 58.4 | not given | 10.344 | 6.45 | 23.2929 |
| 3 | 90 | 7.44 | 14.688 | 2.106 | 44.62181 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.5863 | 1.0989 | 1.72151 / 29.24 | element 1 |
| 2 | 11.5034 | 2.9786 | 1.51821 / 65.04 | element 2 |
| 3 | 30.2408 | d3 | air |  |
| 4 | infinity | 1.6588 | air | stop |
| 5 | -10.5855 | 1.0272 | 1.8061 / 40.95 | element 3 |
| 6 | -26.6139 | 0.0997 | air |  |
| 7 | 18.1864 | 1.0776 | 1.72825 / 28.46 | element 4 |
| 8 | 16.075 | 0.5992 | air |  |
| 9 | 49.7734 | 2.418 | 1.56384 / 60.69 | element 5 |
| 10 | -11.7145 | 0.1994 | air | asphere |
| 11 | -36.4049 | 1.2383 | 1.8061 / 33.27 | element 6 |
| 12 | -22.0972 | d12 | air |  |
| 13 | -18.7079 | 2.3995 | 1.50137 / 56.4 | element 7 |
| 14 | -26.4644 | 1.13 | air | asphere |
| 15 | -17.1323 | 0.8497 | 1.51821 / 65.04 | element 8 |
| 16 | 73.0838 | 1.3998 | 1.6727 / 32.1 | element 9 |
| 17 | 110.9606 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 7.072E-05 | 5.5535E-07 | -1.001E-08 | -1.0004E-10 |
| 14 | 0 | -5.1377E-05 | -1.1688E-07 | 2.4779E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38 | mm | 0.152 | printed | Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 58.4 | mm | 0.234 | printed | Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 90 | mm | 0.36 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A, B, C and D are the aspheric terms of 4th, 6th, 8th and 10th order.
- The table was read by an AI from the text of the patent and traced before it was taken.
