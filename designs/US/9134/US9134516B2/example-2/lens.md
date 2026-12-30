# Zoom lens, 11 elements, 6.9 to 12.6 mm, f/3.6 to 5.8

- lens: US9134516B2/example-2
- source: US9134516B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.9 to 12.6
- f_number: 3.6 to 5.8
- half_field_deg: 50.15 to 32
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and method for
manufacturing zoom lens". It has 11 elements and 3 aspheric surfaces. The focal length is 6.9 to
12.6 mm at f/3.6 to 5.8, with a half field of 50.15 to 32 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d19 |
|---|---|---|---|---|---|
| 1 | 6.9 | 3.6 | 50.15 | 17.66 | 13.751871 |
| 2 | 9.5 | 4.5 | 39.8 | 8.41 | 17.866967 |
| 3 | 12.6 | 5.8 | 32 | 2.5 | 22.672099 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28 | 1.6 | 1.693501 / 53.2 | element 1 |
| 2 | 8.6657 | 8.5 | air | asphere |
| 3 | 200 | 1 | 1.77377 / 47.26 | element 2 |
| 4 | 15.4086 | 5.3617 | air | asphere |
| 5 | 50.2686 | 1 | 1.49782 / 82.51 | element 3 |
| 6 | 12.9745 | 3.1234 | 1.834 / 37.16 | element 4 |
| 7 | 48.8592 | d7 | air |  |
| 8 | 10.7432 | 1.2 | 1.58144 / 40.95 | element 5 |
| 9 | 18.1159 | 4.18 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 19.2017 | 2 | 1.49782 / 82.56 | element 6 |
| 12 | -12.7503 | 0.8 | 1.744 / 44.82 | element 7 |
| 13 | -115.2978 | 1.5 | air |  |
| 14 | 17.2461 | 2.3597 | 1.49782 / 82.56 | element 8 |
| 15 | -9.1207 | 0.8 | 1.719995 / 50.23 | element 9 |
| 16 | -32.7902 | 5.2972 | air |  |
| 17 | 80.8914 | 1 | 1.77377 / 47.26 | element 10, asphere |
| 18 | 11.5205 | 4 | 1.49782 / 82.56 | element 11 |
| 19 | -26.9694 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.4266 | 1.40036E-04 | -4.94433E-07 | 6.7078E-09 | -4.23849E-11 |
| 4 | -8.0504 | 3.33815E-04 | -2.30596E-06 | 2.32236E-08 | -4.68219E-11 |
| 17 | -189.4 | -7.11673E-05 | 7.32974E-07 | -4.46117E-08 | 7.00463E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.9 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.75 | mm | 0.055 | printed | lens table of Example 2 in text.md |
| ih_1 | image height of the chief ray, magnitude | 50.15 deg, position 1 | 7.95 | mm | 0.159 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 9.5 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 17.87 | mm | 0.0715 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 12.6 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 22.67 | mm | 0.0907 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
