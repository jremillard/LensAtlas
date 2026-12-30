# Zoom lens, 13 elements, 18.399 to 27.3 mm, f/4.07 to 4.6

- lens: US5329401A/embodiment-4
- source: US5329401A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.399 to 27.3
- f_number: 4.07 to 4.6
- half_field_deg: 50.75 to 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Super wide angle zoom lens". It has 13 elements
and one aspheric surface. The focal length is 18.399 to 27.3 mm at f/4.07 to 4.6, with a half field
of 50.75 to 38.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 13. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d15 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 18.399 | 4.07 | 50.75 | 20.808 | 3.914 | 5.867 | 34.997882 |
| 2 | 24 | not given | not given | 7.653 | 6.449 | 3.333 | 39.219154 |
| 3 | 27.3 | 4.6 | 38.2 | 2.694 | 7.934 | 1.847 | 41.693886 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90.937 | 2.5 | 1.79668 / 45.4 | element 1, asphere |
| 2 | 31.382 | 13 | air |  |
| 3 | -278.297 | 1.5 | 1.84042 / 43.4 | element 2 |
| 4 | 27.974 | 4 | 1.77279 / 49.5 | element 3 |
| 5 | 30.032 | 8.01 | air |  |
| 6 | 43.281 | 4.7 | 1.80458 / 25.5 | element 4 |
| 7 | 215.269 | d7 | air |  |
| 8 | 22.602 | 1.5 | 1.7552 / 27.6 | element 5 |
| 9 | 12.892 | 5 | 1.4645 / 65.8 | element 6 |
| 10 | -42.867 | 0.1 | air |  |
| 11 | 27.354 | 2 | 1.5186 / 70 | element 7 |
| 12 | 41.149 | d12 | air |  |
| 13 | -55.604 | 1.5 | 1.6968 / 55.6 | element 8 |
| 14 | 16.631 | 2 | 1.73038 / 25.5 | element 9 |
| 15 | 66.434 | d15 | air |  |
| 16 | 17.545 | 3 | 1.73038 / 25.5 | element 10 |
| 17 | 17.053 | 3 | air |  |
| 18 | -27.216 | 3 | 1.6516 / 58.5 | element 11 |
| 19 | -19.139 | 0.1 | air |  |
| 20 | 97.697 | 9 | 1.603 / 65.4 | element 12 |
| 21 | -11.988 | 1.5 | 1.73038 / 25.5 | element 13 |
| 22 | -33.438 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 4.112E-06 | -1.0463E-09 | 2.6766E-13 | 9.4821E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.399 | mm | 0.0736 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 35.003 | mm | 0.14 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 24 | mm | 0.096 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 39.227 | mm | 0.157 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 27.3 | mm | 0.109 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 41.703 | mm | 0.167 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the aperture stop is on the object side of the third lens group, which
  begins with surface 13. Its distance is not printed.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
