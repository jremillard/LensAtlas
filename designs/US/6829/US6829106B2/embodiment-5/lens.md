# Zoom lens, 9 elements, 28.59 to 170.11 mm, f/5.2 to 13.2

- lens: US6829106B2/embodiment-5
- source: US6829106B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 28.59 to 170.11
- f_number: 5.2 to 13.2
- half_field_deg: 35.9 to 7.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "High zoom-ratio zoom lens system". It has 9
elements and 4 aspheric surfaces. The focal length is 28.59 to 170.11 mm at f/5.2 to 13.2, with a
half field of 35.9 to 7.2 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.5 behind surface 13, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d13 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 28.59 | 5.2 | 35.9 | 2.4 | 2.8 | 12.24 | 8.334308 |
| 2 | 74.78 | 12 | 16.3 | 4.32 | 2.8 | 3.62 | 51.422302 |
| 3 | 129.62 | 10.8 | 9.3 | 16.36 | 0.2 | 4.07 | 62.449224 |
| 4 | 170.11 | 13.2 | 7.2 | 17.45 | 0.2 | 2.72 | 86.539187 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -29.25 | 1 | 1.84666 / 23.8 | element 1 |
| 2 | -41.107 | 0.1 | air |  |
| 3 | 32.59 | 3 | 1.48749 / 70.2 | element 2 |
| 4 | -54.106 | d4 | air |  |
| 5 | -13.868 | 0.8 | 1.7725 / 49.6 | element 3, asphere |
| 6 | 12.49 | 0.22 | air |  |
| 7 | 13.822 | 1.99 | 1.84666 / 23.8 | element 4 |
| 8 | 51.816 | d8 | air |  |
| 9 | 12.344 | 1 | 1.84666 / 23.8 | element 5 |
| 10 | 8.5 | 3.23 | 1.48749 / 70.2 | element 6 |
| 11 | -29.829 | 0.1 | air | asphere |
| 12 | 23.365 | 3.03 | 1.48749 / 70.2 | element 7 |
| 13 | -22.363 | d13 | air |  |
| 14 | -55.447 | 3.02 | 1.63 | element 8, asphere |
| 15 | -17.799 | 2.88 | air | asphere |
| 16 | -9.653 | 1.4 | 1.816 / 46.6 | element 9 |
| 17 | -179.994 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | 8.1289E-05 | 3.1065E-07 | -1.1329E-09 |
| 11 | 0 | 9.0877E-05 | 7.3115E-07 | -1.2362E-08 |
| 14 | 0 | -6.9743E-06 | 2.9208E-06 | -3.5497E-09 |
| 15 | 0 | -5.8613E-05 | 2.4932E-06 | 2.0694E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.59 | mm | 0.114 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 74.78 | mm | 0.299 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 129.62 | mm | 0.518 | printed | lens table of Embodiment 5 in text.md |
| f_4 | focal length | position 4 | 170.11 | mm | 0.68 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.29 | mm | 0.05 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 51.14 | mm | 0.205 | printed | lens table of Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 62.08 | mm | 0.248 | printed | lens table of Embodiment 5 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 85.85 | mm | 0.343 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 75.17), `bf_2`
  (calculated 51.42), `f_3` (calculated 130.39), `bf_3` (calculated 62.45), `f_4` (calculated
  171.44), `bf_4` (calculated 86.54). All positions are off in the same direction, so one number of
  the table may be misprinted. It was not found; the table stays as printed.
- The Abbe number of element 8 is printed as 0.0. Only its index is given here.
