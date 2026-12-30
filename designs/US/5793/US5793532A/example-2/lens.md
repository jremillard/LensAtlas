# Zoom lens, 8 elements, 20.3 to 58.8 mm, f/4.65 to 8.07

- lens: US5793532A/example-2
- source: US5793532A
- example: Example 2 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.3 to 58.8
- f_number: 4.65 to 8.07
- half_field_deg: 40.7 to 16.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 8 elements and 3
aspheric surfaces. The focal length is 20.3 to 58.8 mm at f/4.65 to 8.07, with a half field of 40.7
to 16.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d8 | d12 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 20.3 | 4.65 | 40.7 | 5.7279 | 5.5948 | 8.5593 | 4.998162 |
| 2 | 34.6 | 6 | 26.45 | 2.8571 | 5.2235 | 5.8635 | 16.78559 |
| 3 | 58.8 | 8.07 | 16.4 | 3.9901 | 3.888 | 2 | 44.55305 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -49.8533 | 1.32 | 1.6968 / 55.53 | element 1 |
| 2 | 24.6628 | d2 | air | asphere |
| 3 | 60.9118 | 4 | 1.60342 / 38.01 | element 2 |
| 4 | -19.0463 | 0.313 | air |  |
| 5 | -16.3388 | 1.25 | 1.8061 / 40.95 | element 3 |
| 6 | -91.8678 | 0.1 | air |  |
| 7 | 21.9911 | 3.3 | 1.48749 / 70.21 | element 4, asphere |
| 8 | -29.4038 | d8 | air |  |
| 9 | 36.3323 | 1.2 | 1.8061 / 40.95 | element 5 |
| 10 | 9.1673 | 4 | 1.58913 / 61.18 | element 6 |
| 11 | -12.71 | 0.8 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | -12.0003 | 3 | 1.60342 / 38.01 | element 7 |
| 14 | -9.8697 | 3.491 | air |  |
| 15 | -9.4586 | 1.8 | 1.72916 / 54.68 | element 8, asphere |
| 16 | -490 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.4931E-05 | -1.432E-07 | -5.2058E-10 | -9.1854E-12 |
| 7 | 0 | -1.3899E-04 | -7.9048E-07 | -4.1477E-09 | -4.3632E-11 |
| 15 | 0 | 5.5881E-06 | 7.6576E-07 | 1.8428E-09 | -2.7028E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.3 | mm | 0.0812 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 34.6 | mm | 0.138 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 58.8 | mm | 0.235 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints the radius of surface 8 a second time as r6.
- The table was read by an AI from the text of the patent and traced before it was taken.
