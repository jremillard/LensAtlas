# Zoom lens, 13 elements, 1 to 28.171 mm, f/2.87 to 4.63

- lens: US7848028B2/embodiment-4
- source: US7848028B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 1 to 28.171
- f_number: 2.87 to 4.63
- half_field_deg: 38.96 to 1.53
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Variable focal length lens system". It has 13
elements and 3 aspheric surfaces. The focal length is 1 to 28.171 mm at f/2.87 to 4.63, with a half
field of 38.96 to 1.53 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d15 | d17 | d20 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.87 | 38.96 | 0.148 | 10.962 | 0.359 | 0.317 | 3.384 | 0.356 | 2.09 | 0.117854 |
| 2 | 3.86 | 2.95 | 11.03 | 5.436 | 2.949 | 1.317 | 1.734 | 1.967 | 1.36 | 2.515 | 0.117458 |
| 3 | 11.876 | 3.22 | 3.715 | 9.256 | 0.75 | 0.839 | 2.797 | 0.904 | 1.849 | 3.076 | 0.117015 |
| 4 | 28.171 | 4.63 | 1.535 | 10.736 | 0.396 | 0.485 | 3.151 | 0.55 | 3.788 | 1.503 | 0.109081 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.6536 | 0.277 | 1.90366 / 31.1 | element 1 |
| 2 | 9.8484 | 0.927 | 1.497 / 81.6 | element 2 |
| 3 | -54.3931 | 0.04 | air |  |
| 4 | 8.5725 | 0.641 | 1.603 / 65.5 | element 3 |
| 5 | 27.6416 | d5 | air |  |
| 6 | 13.5989 | 0.139 | 1.883 / 40.8 | element 4 |
| 7 | 2.0326 | 1.044 | air |  |
| 8 | -7.8501 | 0.119 | 1.7725 / 49.6 | element 5 |
| 9 | 6.8087 | 0.023 | air |  |
| 10 | 3.752 | 0.416 | 1.94595 / 18 | element 6 |
| 11 | 9.1735 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 4.9316 | 0.661 | 1.6968 / 55.5 | element 7, asphere |
| 14 | -2.413 | 0.119 | 1.68893 / 31.1 | element 8 |
| 15 | -4.8632 | d15 | air |  |
| 16 | -5.5705 | 0.119 | 1.55332 / 71.7 | element 9 |
| 17 | 14.9629 | d17 | air | asphere |
| 18 | 4.3855 | 0.434 | 1.618 / 63.4 | element 10 |
| 19 | -2.8631 | 0.099 | 1.59551 / 39.2 | element 11 |
| 20 | 2.4746 | d20 | air |  |
| 21 | 3.1282 | 0.625 | 1.618 / 63.4 | element 12, asphere |
| 22 | -3.0828 | 0.109 | 1.90366 / 31.1 | element 13 |
| 23 | -5.2078 | d23 | air |  |
| 24 | infinity | 0.184 | 1.5168 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 2 | -7.43296E-03 | -2.86011E-04 | -6.02466E-05 | 1.66653E-05 |
| 17 | 0 | -4.058E-03 | 1.10574E-03 | -1.06782E-03 | 0 |
| 21 | -2.426127 | 4.52525E-03 | 1.00273E-03 | -7.63468E-04 | 1.74763E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.119 | mm | 0.006 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 3.86 | mm | 0.0154 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 11.876 | mm | 0.0475 | printed | lens table of Embodiment 4 in text.md |
| f_4 | focal length | position 4 | 28.171 | mm | 0.113 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
