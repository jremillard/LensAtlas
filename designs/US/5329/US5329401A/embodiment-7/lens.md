# Zoom lens, 13 elements, 18.4 to 27.3 mm, f/4.1

- lens: US5329401A/embodiment-7
- source: US5329401A
- example: Embodiment 7, in text.md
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
| 1 | 18.4 | 4.1 | 50.7 | 17.683 | 4.892 | 9.792 | 44.476112 |
| 2 | 24 | 4.1 | not given | 7.495 | 8.343 | 6.341 | 50.869384 |
| 3 | 27.3 | 4.1 | 38.2 | 3.887 | 10.354 | 4.33 | 54.595014 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.171 | 2.5 | 1.79631 / 40.9 | element 1, asphere |
| 2 | 17.878 | 12 | air |  |
| 3 | -104.815 | 2 | 1.79668 / 45.4 | element 2 |
| 4 | 47.251 | 9.44 | air |  |
| 5 | 48.413 | 3 | 1.69911 / 27.8 | element 3 |
| 6 | 965.152 | d6 | air |  |
| 7 | 32.559 | 1.5 | 1.90265 / 35.7 | element 4 |
| 8 | 17.903 | 5 | 1.49782 / 82.6 | element 5 |
| 9 | -46.322 | 0.1 | air |  |
| 10 | 24.92 | 2 | 1.53172 / 49 | element 6 |
| 11 | 38.591 | d11 | air |  |
| 12 | -45.932 | 2.2 | 1.73038 / 25.5 | element 7 |
| 13 | -14.583 | 1.5 | 1.6968 / 55.6 | element 8 |
| 14 | 111.545 | d14 | air |  |
| 15 | 21.65 | 3 | 1.51454 / 54.6 | element 9 |
| 16 | 65.101 | 0.3 | air |  |
| 17 | 27.419 | 2 | 1.80458 / 25.5 | element 10 |
| 18 | 19.163 | 3 | air |  |
| 19 | 300.132 | 3.7 | 1.51454 / 54.6 | element 11 |
| 20 | -28.447 | 0.1 | air |  |
| 21 | -472.607 | 7.5 | 1.59319 / 67.9 | element 12 |
| 22 | -14.54 | 1.5 | 1.80458 / 25.5 | element 13 |
| 23 | -41.54 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 9.8928E-06 | -6.3815E-09 | 8.6133E-12 | 9.8912E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.4 | mm | 0.0736 | printed | lens table of Embodiment 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 44.471 | mm | 0.178 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 24 | mm | 0.096 | printed | lens table of Embodiment 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 50.862 | mm | 0.203 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 27.3 | mm | 0.109 | printed | lens table of Embodiment 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 54.586 | mm | 0.218 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the aperture stop is on the object side of the third lens group, which
  begins with surface 12. Its distance is not printed.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
