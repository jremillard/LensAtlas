# Zoom lens, 4 elements, 38.934 to 61.109 mm, f/7.1 to 9.6

- lens: US5835287A/embodiment-2
- source: US5835287A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.934 to 61.109
- f_number: 7.1 to 9.6
- half_field_deg: 30.41 to 19.46
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 4
elements and 2 aspheric surfaces. The focal length is 38.934 to 61.109 mm at f/7.1 to 9.6, with a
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

| position | focal length | F-number | half field (deg) | d2 | d5 | d9 |
|---|---|---|---|---|---|---|
| 1 | 38.934 | 7.1 | 30.41 | 11.269 | 14.925 | 34.330125 |
| 2 | 50.4 | 8.3 | 23.02 | 6.921 | 6.792 | 42.46496 |
| 3 | 61.109 | 9.6 | 19.465 | 4.753 | 0.1269 | 49.130311 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -38.842 | 1.512 | 1.8061 / 40.73 | element 1 |
| 2 | 81.2232 | d2 | air |  |
| 3 | 44.3813 | 2.52 | 1.49108 / 57.57 | element 2, asphere |
| 4 | -44.1559 | 1.26 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | 14.8357 | 5.04 | 1.48749 / 70.45 | element 3 |
| 7 | -88.5921 | 5.88 | air |  |
| 8 | -205.7817 | 1.638 | 1.58518 / 30.24 | element 4, asphere |
| 9 | 21.4132 | d9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -2.56342E-05 | 2.81287E-06 | -1.5783E-07 | 3.09176E-09 |
| 8 | 0 | -8.42142E-05 | -5.45375E-07 | 1.1428E-10 | -9.56773E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.934 | mm | 0.156 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 34.328 | mm | 0.137 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 50.4 | mm | 0.202 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 42.46 | mm | 0.17 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 61.109 | mm | 0.244 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 49.126 | mm | 0.197 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
