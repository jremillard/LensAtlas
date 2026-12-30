# Zoom lens for a video camera, 11 elements, 3.51 to 38.46 mm, f/1.83 to 1.88

- lens: US5548445A/table-5
- source: US5548445A
- example: Table 5 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.51 to 38.46
- f_number: 1.83 to 1.88
- half_field_deg: 35.05 to 3.15
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens system". It has 11 elements
and 1 aspheric surface. The focal length is 3.51 to 38.46 mm at f/1.83 to 1.88, with a half field of
35.05 to 3.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d17 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.51 | 1.83 | 35.05 | 0.338 | 17.663 | 5.087 | 0.103 | 3.719596 |
| 2 | 14.7 | 2.27 | not given | 10.838 | 7.163 | 0.665 | 4.526 | 3.6484 |
| 3 | 38.46 | 1.88 | 3.15 | 15.338 | 2.663 | 4.311 | 0.879 | 3.039738 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.7507 | 0.915 | 1.84666 / 23.8 | element 1 |
| 2 | 18.7187 | 5.4124 | 1.63854 / 55.5 | element 2 |
| 3 | -1066.4569 | 0.0675 | air |  |
| 4 | 19.2556 | 2.5985 | 1.63854 / 55.5 | element 3 |
| 5 | 76.3671 | d5 | air |  |
| 6 | 101.5753 | 0.615 | 1.72 / 50.3 | element 4 |
| 7 | 5.7721 | 2.4975 | air |  |
| 8 | -9.889 | 0.5925 | 1.72 / 50.3 | element 5 |
| 9 | 6.75 | 1.6575 | 1.80518 / 25.5 | element 6 |
| 10 | 449.6841 | d10 | air |  |
| 11 | infinity | 1.4325 | air | stop |
| 12 | 16.0424 | 3 | 1.58913 / 61.2 | element 7, asphere |
| 13 | -9.2595 | 0.3825 | air |  |
| 14 | -7.6878 | 1.0125 | 1.84666 / 23.8 | element 8 |
| 15 | -12.7236 | d15 | air |  |
| 16 | 43.2117 | 1.7175 | 1.62041 / 60.3 | element 9 |
| 17 | -21.8256 | d17 | air |  |
| 18 | 10.7237 | 0.8025 | 1.80518 / 25.5 | element 10 |
| 19 | 6.6645 | 0.6025 | air |  |
| 20 | 11.1632 | 2.415 | 1.51633 / 64.1 | element 11 |
| 21 | -19.479 | 1 | air |  |
| 22 | infinity | 5 | 1.51633 / 64.1 | plate |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -4.7655239 | 6.0951726E-05 | -2.6395884E-07 | 5.8622639E-09 | 3.1312991E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.51 | mm | 0.014 | printed | Table 5 in text.md |
| f_2 | focal length | position 2 | 14.7 | mm | 0.0588 | printed | Table 5 in text.md |
| f_3 | focal length | position 3 | 38.46 | mm | 0.154 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic constant is printed in the form 1+K; 1 is subtracted here.
- With an object at infinity the image moves toward the lens by about 0.8 mm at the longest focal
  length. With an object at about 2 m, which the patent does not mention, it stays in place within
  0.04 mm at all three positions. So the zoom distances were most likely calculated for such an
  object.
- The table was read by an AI from the text of the patent and traced before it was taken.
