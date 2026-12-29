# Zoom lens, 7 elements, 40.2 to 116.4 mm, f/4.1 to 8.2

- lens: US5539582A/table-9
- source: US5539582A
- example: Table 9, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 40.2 to 116.4
- f_number: 4.1 to 8.2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 7 elements and 3
aspheric surfaces. The focal length is 40.2 to 116.4 mm at f/4.1 to 8.2. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d5 | d12 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 40.2 | 4.1 | not given | 14.973 | 6.686 | 14.637 | 13.867504 |
| 2 | 68.4 | 6.1 | not given | 7.835 | 6.686 | 6.485 | 40.88775 |
| 3 | 116.4 | 8.2 | not given | 2.4 | 0.686 | 3.35 | 74.981982 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 121.418 | 1.226 | 1.72 / 52.14 | element 1 |
| 2 | 18.55 | 2.061 | air |  |
| 3 | 20.192 | 4.457 | 1.68893 / 31.16 | element 2 |
| 4 | 46.835 | d4 | air |  |
| 5 | infinity | d5 | air |  |
| 6 | 15.757 | 5.014 | 1.60311 / 60.74 | element 3, asphere |
| 7 | -1556.274 | 0.557 | air | asphere |
| 8 | -92.764 | 4.457 | 1.84666 / 23.82 | element 4 |
| 9 | 20.204 | 1.449 | air |  |
| 10 | 36.884 | 4.067 | 1.66446 / 35.84 | element 5 |
| 11 | -23.216 | 1.839 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | -68.221 | 4.179 | 1.5834 / 30.23 | element 6, asphere |
| 14 | -19.576 | 2.73 | air |  |
| 15 | -12.696 | 1.114 | 1.72 / 50.31 | element 7 |
| 16 | -173.269 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -1.1865E-05 | 7.0485E-07 | -2.3732E-08 | 3.4975E-10 | -1.8569E-12 |
| 7 | 0 | 3.0289E-05 | 5.4341E-07 | -2.1916E-08 | 3.9067E-10 | -2.4155E-12 |
| 13 | 0 | 3.8286E-05 | -3.2483E-07 | 1.0535E-08 | -1.1131E-10 | 5.0736E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40.2 | mm | 0.161 | printed | lens table of Table 9 in text.md |
| f_2 | focal length | position 2 | 68.4 | mm | 0.274 | printed | lens table of Table 9 in text.md |
| f_3 | focal length | position 3 | 116.4 | mm | 0.466 | printed | lens table of Table 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
