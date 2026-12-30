# Zoom lens, 6 elements, 4.75 to 15.92 mm, f/3.33 to 5.86

- lens: US7817350B2/example-i-lens-table-2
- source: US7817350B2
- example: Example I lens table 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.75 to 15.92
- f_number: 3.33 to 5.86
- half_field_deg: 33.98 to 12.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 6 elements and 6 aspheric surfaces. The focal length is 4.75 to 15.92 mm at f/3.33 to 5.86,
with a half field of 33.98 to 12.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 4.75 | 3.33 | 33.98 | 15.79 | 2.7 | 5.95037 |
| 2 | 8.71 | 4.22 | 20.84 | 6.73 | 8.55 | 5.335784 |
| 3 | 15.92 | 5.86 | 12.9 | 1.94 | 17.88 | 4.007005 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 290.544 | 1.1 | 1.8047 / 41 | element 1 |
| 2 | 5.436 | 1.696 | air | asphere |
| 3 | 9.716 | 1.972 | 1.9972 / 20.6 | element 2, asphere |
| 4 | 23.479 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 4.453 | 2.251 | 1.8047 / 41 | element 3, asphere |
| 7 | -9.203 | 0.4 | 1.7552 / 27.5 | element 4 |
| 8 | 3.869 | 0.71 | air |  |
| 9 | 14.428 | 1.029 | 1.52996 / 55.8 | element 5, asphere |
| 10 | -16.526 | d10 | air |  |
| 11 | 19.838 | 1.608 | 1.66547 / 55.2 | element 6, asphere |
| 12 | -29.155 | d12 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.681743 | -3.15467E-04 | 6.63469E-06 | -7.73202E-07 | 2.98635E-08 | -3.65093E-10 |
| 3 | -0.444787 | -3.41487E-05 | 3.22253E-06 | -4.91718E-07 | 2.06445E-08 | -2.57922E-10 |
| 6 | -0.56273 | 1.84798E-04 | 2.79632E-05 | -2.4343E-06 | -3.7977E-07 | 1.26097E-07 |
| 9 | 0 | -5.22256E-04 | 1.60055E-04 | -1.21439E-04 | 3.54027E-05 | -4.08827E-06 |
| 11 | 0 | 3.49196E-04 | -1.5987E-05 | -1.77726E-06 | 1.13158E-07 | -2.25382E-09 |
| 12 | 0 | 9.14216E-04 | -5.94809E-05 | 8.65461E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.75 | mm | 0.019 | printed | lens table of Example I lens table 2 in text.md |
| f_2 | focal length | position 2 | 8.71 | mm | 0.0348 | printed | lens table of Example I lens table 2 in text.md |
| f_3 | focal length | position 3 | 15.92 | mm | 0.0637 | printed | lens table of Example I lens table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent mentions two plane plates in front of the image and gives no dimensions, so the last
  thickness here is longer than the printed d12 (4.48, 3.89, 2.57).
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
