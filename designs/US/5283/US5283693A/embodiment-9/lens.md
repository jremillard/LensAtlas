# Zoom lens, 5 elements, 36 to 68 mm, f/4.6 to 5.6

- lens: US5283693A/embodiment-9
- source: US5283693A
- example: Embodiment 9, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 4.6 to 5.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 5
elements and 6 aspheric surfaces. The focal length is 36 to 68 mm at f/4.6 to 5.6. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 |
|---|---|---|---|---|---|
| 1 | 36 | 4.6 | not given | 26.505 | 55.168089 |
| 2 | 50 | 5.2 | not given | 12.817 | 67.636545 |
| 3 | 68 | 5.6 | not given | 3.5 | 83.665707 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -380.567 | 1.459 | 1.7856 / 42.81 | element 1 |
| 2 | 16.256 | 6.026 | air | asphere |
| 3 | 45.168 | 3.215 | 1.70055 / 30.11 | element 2 |
| 4 | -123.671 | d4 | air | asphere |
| 5 | 18.125 | 5.359 | 1.58913 / 61.11 | element 3, asphere |
| 6 | -207.705 | 5.668 | air |  |
| 7 | -56.432 | 3.056 | 1.84666 / 23.82 | element 4, asphere |
| 8 | 88.57 | 3 | air | asphere |
| 9 | -26.323 | 2.781 | 1.5168 / 64.2 | element 5, asphere |
| 10 | -16.275 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -1.5505E-05 | 8.3879E-08 | -2.4127E-09 | 2.3757E-11 | -8.0847E-14 |
| 4 | 0 | -1.1854E-05 | 5.3054E-08 | -1.4796E-09 | 1.2514E-11 | -5.1061E-14 |
| 5 | 0 | -1.1644E-06 | 8.2535E-08 | -1.6456E-09 | 1.5146E-11 | -6.1958E-14 |
| 7 | 0 | -2.2564E-05 | 2.8631E-08 | 4.071E-10 | 9.4855E-12 | 4.3296E-14 |
| 8 | 0 | 1.8334E-05 | -5.5751E-08 | 1.8495E-10 | 2.0056E-11 | 2.5087E-14 |
| 9 | 0 | -1.3083E-05 | -3.1645E-07 | 6.3373E-10 | -1.0362E-12 | -2.6952E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 9 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
