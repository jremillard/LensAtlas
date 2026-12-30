# Camera lens, 13 elements, 235 mm, f/2.88

- lens: US6512633B2/embodiment-2
- source: US6512633B2
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 235
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Co., LTD from the patent "Optical system for compensation of image shake".
It has 13 elements and 2 aspheric surfaces. The focal length is 235 mm at f/2.88. The table gives it
focused at infinity and at one near distance, to a magnification of -0.14.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d10 | d15 |
|---|---|---|---|
| 1 | infinity | 2.39 | 16.33 |
| 2 | 1774.95 | 11.331 | 7.39 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 104.188 | 12.746 | 1.4952 / 79.74 | element 1 |
| 2 | -195.766 | 0.335 | air |  |
| 3 | 96.53 | 11.551 | 1.4952 / 79.74 | element 2 |
| 4 | -1140.836 | 3 | air |  |
| 5 | -219.508 | 2.947 | 1.6942 / 39.56 | element 3 |
| 6 | 114.371 | 62.136 | air |  |
| 7 | -5074.082 | 1.992 | 1.65446 / 33.86 | element 4 |
| 8 | -342.859 | 1.075 | air |  |
| 9 | 65.7 | 3.186 | 1.60331 / 60.74 | element 5 |
| 10 | 127.711 | d10 | air |  |
| 11 | -581.189 | 5.178 | 1.71736 / 29.42 | element 6 |
| 12 | -56.751 | 1.474 | 1.60311 / 60.74 | element 7 |
| 13 | 97.769 | 3 | air |  |
| 14 | -171.507 | 1.354 | 1.67 / 57.07 | element 8 |
| 15 | 70.351 | d15 | air |  |
| 16 | infinity | 1 | air | stop |
| 17 | 180.137 | 2.5 | 1.6968 / 56.47 | element 9 |
| 18 | -285.988 | 2 | air |  |
| 19 | 50.754 | 6 | 1.5817 / 69.75 | element 10 |
| 20 | -76.544 | 1.2 | 1.80741 / 31.59 | element 11 |
| 21 | -242.222 | 1.144 | air | asphere |
| 22 | 95.286 | 4 | 1.7725 / 49.77 | element 12, asphere |
| 23 | 36.589 | 5 | air |  |
| 24 | -55.333 | 2 | 1.7106 / 43.25 | element 13 |
| 25 | -45.886 | 7.392 | air |  |
| 26 | infinity | 1.434 | 1.5168 / 64.2 |  |
| 27 | infinity | 62.666085 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 21 | 0 | 6.4731E-07 | -4.5499E-10 |
| 22 | 0 | 3.4257E-08 | -4.77374E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 235 | mm | 0.94 | printed | lens table of Embodiment 2 in text.md |
| image_2 | paraxial image behind the last surface | position 2 | 62.6661 | mm | 0.25 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Doubtful: on the axis the light spreads over 0.2 mm, in embodiments 1 and 3 over 0.02 mm. One
  number is probably misprinted. The best single change is A4 of surface 21, 4.4731E-07 for the
  printed 6.4731E-07 (0.006 mm), but others also help, so the printed numbers stay.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 10, 15 of the patent change with the object distance. The table gives all
  printed settings.
