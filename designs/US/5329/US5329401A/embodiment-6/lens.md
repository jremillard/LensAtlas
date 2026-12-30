# Zoom lens, 13 elements, 18.4 to 27.3 mm, f/4.1

- lens: US5329401A/embodiment-6
- source: US5329401A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.4 to 27.3
- f_number: 4.1
- half_field_deg: 50.7 to 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Super wide angle zoom lens". It has 13 elements
and one aspheric surface. The focal length is 18.4 to 27.3 mm at f/4.1, with a half field of 50.7 to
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
| 1 | 18.4 | 4.1 | 50.7 | 18.461 | 4.326 | 8.551 | 42.382177 |
| 2 | 24 | 4.1 | not given | 5.351 | 6.557 | 6.816 | 46.844812 |
| 3 | 27.3 | 4.1 | 38.2 | 0.3 | 7.846 | 5.813 | 49.422874 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.716 | 2 | 1.86994 / 39.8 | element 1, asphere |
| 2 | 18.989 | 14 | air |  |
| 3 | -86.359 | 1.6 | 1.84042 / 43.4 | element 2 |
| 4 | 75.253 | 18.95 | air |  |
| 5 | 95.685 | 3 | 1.69911 / 27.8 | element 3 |
| 6 | 735.641 | d6 | air |  |
| 7 | 24.693 | 1.5 | 1.90265 / 35.7 | element 4 |
| 8 | 16.576 | 4.5 | 1.4645 / 65.8 | element 5 |
| 9 | -68.174 | 0.1 | air |  |
| 10 | 34.47 | 2.75 | 1.51454 / 54.6 | element 6 |
| 11 | -139.738 | d11 | air |  |
| 12 | -65.912 | 2.2 | 1.73038 / 25.5 | element 7 |
| 13 | -16.57 | 1.5 | 1.7481 / 52.3 | element 8 |
| 14 | 36.691 | d14 | air |  |
| 15 | 22.288 | 3 | 1.49782 / 82.5 | element 9 |
| 16 | 81.627 | 0.3 | air |  |
| 17 | 33.611 | 2 | 1.80458 / 25.5 | element 10 |
| 18 | 20.491 | 3.6 | air |  |
| 19 | -43.822 | 3.5 | 1.51454 / 54.6 | element 11 |
| 20 | -20.698 | 0.1 | air |  |
| 21 | 77.825 | 7 | 1.49782 / 82.5 | element 12 |
| 22 | -18.604 | 1.5 | 1.86074 / 23 | element 13 |
| 23 | -38.417 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 5.6396E-06 | 3.1551E-09 | -6.9514E-12 | 1.4709E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.4 | mm | 0.0736 | printed | lens table of Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 42.382 | mm | 0.17 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 24 | mm | 0.096 | printed | lens table of Embodiment 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 46.845 | mm | 0.187 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 27.3 | mm | 0.109 | printed | lens table of Embodiment 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 49.423 | mm | 0.198 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the aperture stop is on the object side of the third lens group, which
  begins with surface 12. Its distance is not printed.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
