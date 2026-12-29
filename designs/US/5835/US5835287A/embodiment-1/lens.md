# Zoom lens, 4 elements, 38.934 to 61.109 mm, f/7.5 to 9.6

- lens: US5835287A/embodiment-1
- source: US5835287A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.934 to 61.109
- f_number: 7.5 to 9.6
- half_field_deg: 30.41 to 19.46
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 4
elements and 2 aspheric surfaces. The focal length is 38.934 to 61.109 mm at f/7.5 to 9.6, with a
half field of 30.41 to 19.46 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d4 | d9 |
|---|---|---|---|---|---|---|
| 1 | 38.934 | 7.5 | 30.41 | 6.557 | 15.112 | 40.071179 |
| 2 | 50.399 | 8.6 | 23.2 | 5.346 | 7.807 | 47.376144 |
| 3 | 61.109 | 9.6 | 19.465 | 5.493 | 1.606 | 53.577853 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -112.6286 | 1.512 | 1.7725 / 49.61 | element 1 |
| 2 | 31.0834 | d2 | air |  |
| 3 | 23.3061 | 2.772 | 1.49108 / 57.57 | element 2, asphere |
| 4 | 50.2256 | d4 | air |  |
| 5 | infinity | 1.26 | air | stop |
| 6 | 14.0516 | 2.772 | 1.618 / 63.38 | element 3 |
| 7 | -162.656 | 6.678 | air |  |
| 8 | -101.6122 | 1.638 | 1.58518 / 30.24 | element 4, asphere |
| 9 | 26.8793 | d9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.16658E-05 | 5.26325E-09 | -4.50842E-11 | -1.14219E-12 |
| 8 | 0 | -1.6104E-04 | 1.18909E-06 | -1.06506E-07 | 1.56337E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.934 | mm | 0.156 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40.071 | mm | 0.16 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 50.399 | mm | 0.202 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 47.375 | mm | 0.19 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 61.109 | mm | 0.244 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 53.576 | mm | 0.214 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
