# Zoom lens for a video camera, 11 elements, 3.31 to 36.94 mm, f/1.86 to 2.01

- lens: US5548445A/table-3
- source: US5548445A
- example: Table 3 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.31 to 36.94
- f_number: 1.86 to 2.01
- half_field_deg: 35.55 to 3.25
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens system". It has 11 elements
and 1 aspheric surface. The focal length is 3.31 to 36.94 mm at f/1.86 to 2.01, with a half field of
35.55 to 3.25 degrees. The table gives 3 positions.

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
| 1 | 3.31 | 1.86 | 35.55 | 0.338 | 17.663 | 6.906 | 0.105 | 3.719633 |
| 2 | 14.17 | 2.32 | not given | 10.838 | 7.163 | 0.981 | 6.029 | 3.656179 |
| 3 | 36.94 | 2.01 | 3.25 | 15.338 | 2.663 | 4.479 | 2.531 | 3.122655 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.2901 | 0.915 | 1.84666 / 23.8 | element 1 |
| 2 | 18.0535 | 5.6606 | 1.63854 / 55.5 | element 2 |
| 3 | -420.7228 | 0.0675 | air |  |
| 4 | 19.7702 | 2.1199 | 1.63854 / 55.5 | element 3 |
| 5 | 82.532 | d5 | air |  |
| 6 | 112.7805 | 0.615 | 1.72 / 50.3 | element 4 |
| 7 | 5.5515 | 2.4975 | air |  |
| 8 | -11.1398 | 0.5925 | 1.72 / 50.3 | element 5 |
| 9 | 6.75 | 1.6575 | 1.80518 / 25.5 | element 6 |
| 10 | 92.0808 | d10 | air |  |
| 11 | infinity | 1.4325 | air | stop |
| 12 | 17.3786 | 3 | 1.58913 / 61.2 | element 7, asphere |
| 13 | -9.151 | 0.3825 | air |  |
| 14 | -7.9637 | 1.0125 | 1.84666 / 23.8 | element 8 |
| 15 | -13.9909 | d15 | air |  |
| 16 | 56.55 | 1.7175 | 1.62041 / 60.3 | element 9 |
| 17 | -20.8837 | d17 | air |  |
| 18 | 9.5746 | 0.8025 | 1.80518 / 25.5 | element 10 |
| 19 | 6.3503 | 0.6025 | air |  |
| 20 | 10.5494 | 2.415 | 1.51633 / 64.1 | element 11 |
| 21 | -17.2019 | 1 | air |  |
| 22 | infinity | 5 | 1.51633 / 64.1 | plate |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -4.7799032 | 3.007304E-05 | -2.7391342E-07 | 5.8599429E-09 | 3.1263806E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.31 | mm | 0.014 | printed | Table 3 in text.md |
| f_2 | focal length | position 2 | 14.17 | mm | 0.097 | printed | Table 3 in text.md |
| f_3 | focal length | position 3 | 36.94 | mm | 0.148 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic constant is printed in the form 1+K; 1 is subtracted here.
- With an object at infinity the image moves toward the lens by about 0.8 mm at the longest focal
  length. With an object at about 2 m, which the patent does not mention, it stays in place within
  0.04 mm at all three positions. So the zoom distances were most likely calculated for such an
  object.
- The table was read by an AI from the text of the patent and traced before it was taken.
