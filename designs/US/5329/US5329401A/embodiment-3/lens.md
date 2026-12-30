# Zoom lens, 13 elements, 18.4 to 27.3 mm, f/4.1

- lens: US5329401A/embodiment-3
- source: US5329401A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.4 to 27.3
- f_number: 4.1
- half_field_deg: 50.6 to 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Super wide angle zoom lens". It has 13 elements
and one aspheric surface. The focal length is 18.4 to 27.3 mm at f/4.1, with a half field of 50.6 to
38.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 12. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 18.4 | 4.1 | 50.6 | 17.323 | 4.87 | 8.112 | 42.973953 |
| 2 | 24 | 4.1 | not given | 6.811 | 7.898 | 5.084 | 48.58354 |
| 3 | 27.3 | 4.1 | 38.2 | 2.987 | 9.649 | 3.333 | 51.827818 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.794 | 2.5 | 1.79631 / 40.9 | element 1, asphere |
| 2 | 17.702 | 12 | air |  |
| 3 | -83.638 | 2 | 1.79668 / 45.4 | element 2 |
| 4 | 47.407 | 10.7 | air |  |
| 5 | 50.613 | 3 | 1.69911 / 27.8 | element 3 |
| 6 | 511.053 | d6 | air |  |
| 7 | 28.622 | 1.5 | 1.90265 / 35.7 | element 4 |
| 8 | 17.512 | 5 | 1.4645 / 65.8 | element 5 |
| 9 | -37.213 | 0.1 | air |  |
| 10 | 28.185 | 2 | 1.51454 / 54.6 | element 6 |
| 11 | 54.221 | d11 | air |  |
| 12 | -50.475 | 2 | 1.73038 / 25.5 | element 7 |
| 13 | -17.366 | 1.5 | 1.7481 / 52.3 | element 8 |
| 14 | 90.015 | d14 | air |  |
| 15 | 21.344 | 3 | 1.51835 / 60.3 | element 9 |
| 16 | 47.51 | 1 | air |  |
| 17 | 25.698 | 2 | 1.80458 / 25.5 | element 10 |
| 18 | 19.106 | 3.2 | air |  |
| 19 | -108.848 | 3.5 | 1.51454 / 54.6 | element 11 |
| 20 | -24.56 | 0.1 | air |  |
| 21 | -1489.718 | 6.5 | 1.60311 / 60.6 | element 12 |
| 22 | -13.865 | 1.5 | 1.80458 / 25.5 | element 13 |
| 23 | -34.842 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 8.9224E-06 | -4.7558E-09 | 8.2136E-12 | 3.3662E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.4 | mm | 0.0736 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 42.968 | mm | 0.172 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 24 | mm | 0.096 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 48.575 | mm | 0.194 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 27.3 | mm | 0.109 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 51.818 | mm | 0.207 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the aperture stop is on the object side of the third lens group, which
  begins with surface 12. Its distance is not printed.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
