# Zoom lens, 8 elements, 6.32 to 18.202 mm, f/2.6 to 4.94

- lens: US7522347B2/embodiment-7
- source: US7522347B2
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.32 to 18.202
- f_number: 2.6 to 4.94
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom optical system and electronic imaging
apparatus using the same". It has 8 elements and 7 aspheric surfaces. The focal length is 6.32 to
18.202 mm at f/2.6 to 4.94. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 3.84.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d10 | d12 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 6.32 | 2.601 | not given | 12.667 | 2.624 | 2.542 | 0.367723 |
| 2 | 10.491 | 3.44 | not given | 6.493 | 6.366 | 2.437 | 0.370544 |
| 3 | 18.202 | 4.944 | not given | 2.33 | 12.953 | 2.55 | 0.369579 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.763 | 0.9 | 1.58313 / 59.38 | element 1, asphere |
| 2 | 12.899 | 0.411 | 1.63494 / 23.22 | element 2, asphere |
| 3 | 26.212 | d3 | air | asphere |
| 4 | 4.842 | 1.769 | 1.80139 / 45.46 | element 3, asphere |
| 5 | -17.622 | 0.1 | air | asphere |
| 6 | infinity | 0.2 | air | stop |
| 7 | 13.79 | 1.13 | 1.801 / 34.97 | element 4 |
| 8 | -11.621 | 0.007 | 1.56384 / 60.67 | element 5 |
| 9 | -11.621 | 0.5 | 1.80518 / 25.42 | element 6 |
| 10 | 3.138 | d10 | air |  |
| 11 | -37.451 | 2.39 | 1.52542 / 55.78 | element 7 |
| 12 | -5.671 | d12 | air | asphere |
| 13 | -11.611 | 1 | 1.52542 / 55.78 | element 8, asphere |
| 14 | -10 | 0.13 | air |  |
| 15 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 16 | infinity | 0.2 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -11.8073 | -4.3618E-04 | 3.8856E-05 | -1.3045E-06 | 1.5738E-08 |
| 2 | -68.5453 | 1.2061E-03 | -2.3931E-05 | 2.6541E-07 | 0 |
| 3 | -77.8212 | 2.0577E-04 | 3.6533E-05 | -1.6516E-06 | 2.1313E-08 |
| 4 | -2.5494 | 1.862E-03 | -9.3264E-05 | -3.0629E-06 | 0 |
| 5 | -4.6926 | 8.2896E-04 | -1.6537E-04 | 5.9244E-06 | 0 |
| 12 | -1.6436 | -4.5607E-04 | 1.395E-06 | 2.7378E-07 | -5.72E-09 |
| 13 | -0.9892 | -2.1476E-03 | 6.9184E-05 | -1.2423E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.32 | mm | 0.0253 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 10.491 | mm | 0.042 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 18.202 | mm | 0.0728 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the patent prints the height y07 = 2.688 mm at seven tenths of the largest image height.
