# Zoom lens, 7 elements, 39 to 195.7 mm, f/4.5 to 12.4

- lens: US6657792B2/embodiment-5
- source: US6657792B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 195.7
- f_number: 4.5 to 12.4
- half_field_deg: 28.1 to 6.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Corporation from the patent "Zoom lens system". It has 7 elements and 3
aspheric surfaces. The focal length is 39 to 195.7 mm at f/4.5 to 12.4, with a half field of 28.1 to
6.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1 behind surface 9, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d6 | d9 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 39 | 4.5 | 28.1 | 2.5 | 4.5 | 15.99 | 9.312054 |
| 2 | 109.78 | 7.5 | 10.9 | 14.45 | 1.99 | 6.2 | 43.116254 |
| 3 | 195.7 | 12.4 | 6.2 | 17.45 | 1 | 2.78 | 84.411147 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -35.287 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | -44.491 | 0.1 | air |  |
| 3 | 22.08 | 3 | 1.497 / 81.6 | element 2 |
| 4 | 323.124 | d4 | air |  |
| 5 | -18.846 | 1 | 1.618 / 63.4 | element 3 |
| 6 | 36.62 | d6 | air |  |
| 7 | 17.807 | 1 | 1.84666 / 23.8 | element 4 |
| 8 | 14.088 | 4.2 | 1.58913 / 61.2 | element 5 |
| 9 | -18.408 | d9 | air | asphere |
| 10 | 67.766 | 3 | 1.58547 / 29.9 | element 6, asphere |
| 11 | -63.481 | 3.45 | air | asphere |
| 12 | -10.956 | 1.5 | 1.72916 / 54.7 | element 7 |
| 13 | 156.316 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 9 | 0 | 7.1252E-05 | -1.4086E-07 | 0 |
| 10 | 0 | 5.1542E-05 | -7.3993E-07 | 8.6383E-09 |
| 11 | 0 | -4.8855E-05 | -3.3759E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.3 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 109.78 | mm | 0.439 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 43.14 | mm | 0.173 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 195.7 | mm | 0.783 | printed | lens table of Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 84.3 | mm | 0.337 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says 1.0 mm behind the third lens group, "surface No. 10". In this embodiment the
  third lens group ends at surface 9; surface 10 is the first one of the next group. So the stop is
  given 1 mm behind surface 9.
