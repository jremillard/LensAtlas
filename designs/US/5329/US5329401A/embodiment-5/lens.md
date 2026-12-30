# Zoom lens, 14 elements, 18.4 to 27.3 mm, f/4.6

- lens: US5329401A/embodiment-5
- source: US5329401A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.4 to 27.3
- f_number: 4.6
- half_field_deg: 50.65 to 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Super wide angle zoom lens". It has 14 elements
and one aspheric surface. The focal length is 18.4 to 27.3 mm at f/4.6, with a half field of 50.65
to 38.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 13. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d15 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 18.4 | 4.6 | 50.65 | 9.147 | 6.616 | 8.058 | 50.195679 |
| 2 | 24 | 4.6 | not given | 2.641 | 10.597 | 4.076 | 57.570693 |
| 3 | 27.3 | 4.6 | 38.2 | 0.502 | 12.842 | 1.832 | 61.725764 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.498 | 1.8 | 1.86994 / 39.8 | element 1, asphere |
| 2 | 15.829 | 11 | air |  |
| 3 | -48.419 | 1.5 | 1.84042 / 43.3 | element 2 |
| 4 | 479.543 | 13.69 | air |  |
| 5 | 42.228 | 4.3 | 1.69911 / 27.8 | element 3 |
| 6 | -30.868 | 1.3 | 1.90265 / 35.7 | element 4 |
| 7 | 218.115 | d7 | air |  |
| 8 | 44.084 | 1.5 | 1.80384 / 33.9 | element 5 |
| 9 | 18.238 | 4 | 1.4645 / 65.7 | element 6 |
| 10 | -110.754 | 0.1 | air |  |
| 11 | 36.956 | 4 | 1.51454 / 54.6 | element 7 |
| 12 | -48.126 | d12 | air |  |
| 13 | -36.432 | 3 | 1.7847 / 26.1 | element 8 |
| 14 | -16.787 | 1.5 | 1.7481 / 52.3 | element 9 |
| 15 | 164.469 | d15 | air |  |
| 16 | 21.601 | 2.5 | 1.51835 / 60.2 | element 10 |
| 17 | 37.689 | 1 | air |  |
| 18 | 23.788 | 2 | 1.80458 / 25.5 | element 11 |
| 19 | 19.149 | 3.7 | air |  |
| 20 | -285.297 | 4 | 1.51454 / 54.6 | element 12 |
| 21 | -23.565 | 0.2 | air |  |
| 22 | 115.249 | 7 | 1.49782 / 82.5 | element 13 |
| 23 | -16.557 | 1.5 | 1.80458 / 25.5 | element 14 |
| 24 | -43.42 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.5694E-05 | -1.1607E-08 | 1.8735E-11 | 2.8146E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.4 | mm | 0.0736 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 50.193 | mm | 0.201 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 24 | mm | 0.096 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 57.567 | mm | 0.23 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 27.3 | mm | 0.109 | printed | lens table of Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 61.723 | mm | 0.247 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the aperture stop is on the object side of the third lens group, which
  begins with surface 13. Its distance is not printed.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
