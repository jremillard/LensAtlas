# Zoom lens, 10 elements, 38.809 to 110.516 mm, f/4.1 to 8.2

- lens: US5654829A/embodiment-2
- source: US5654829A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.809 to 110.516
- f_number: 4.1 to 8.2
- half_field_deg: 29.3 to 10.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 10 elements with spherical
surfaces only. The focal length is 38.809 to 110.516 mm at f/4.1 to 8.2, with a half field of 29.3
to 10.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d7 | d9 | d13 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 38.8095 | 4.1 | 29.3 | 2.0894 | 4.0239 | 2.7541 | 15.3352 | 9.594391 |
| 2 | 75.3488 | 6.2 | 15.5 | 12.0857 | 2.6978 | 4.0802 | 5.339 | 32.46897 |
| 3 | 110.5161 | 8.2 | 10.8 | 16.2726 | 1.5123 | 5.2657 | 1.1521 | 52.07755 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.0525 | 3.89 | 1.5186 / 69.98 | element 1 |
| 2 | -38.2984 | 1.38 | 1.86074 / 23.01 | element 2 |
| 3 | -67.7399 | d3 | air |  |
| 4 | -21.1121 | 1.26 | 1.7481 / 52.3 | element 3 |
| 5 | 18.7929 | 0.88 | air |  |
| 6 | 18.5014 | 1.88 | 1.86074 / 23.01 | element 4 |
| 7 | 57.8271 | d7 | air |  |
| 8 | 107.9504 | 1.76 | 1.5186 / 69.98 | element 5 |
| 9 | -25.861 | d9 | air |  |
| 10 | infinity | 1.88 | air | stop |
| 11 | 40.0922 | 3.27 | 1.5186 / 69.98 | element 6 |
| 12 | -10.724 | 1.51 | 1.80518 / 25.35 | element 7 |
| 13 | -19.5245 | d13 | air |  |
| 14 | -149.4337 | 2.89 | 1.80518 / 25.35 | element 8 |
| 15 | -26.0698 | 1.63 | air |  |
| 16 | -32.987 | 1.38 | 1.84042 / 43.35 | element 9 |
| 17 | -169.9714 | 3.77 | air |  |
| 18 | -16.6274 | 1.51 | 1.77279 / 49.45 | element 10 |
| 19 | -294.9845 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.8095 | mm | 0.155 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 75.3488 | mm | 0.301 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 110.5161 | mm | 0.442 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.5997 | mm | 0.0384 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 32.4714 | mm | 0.13 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 52.0738 | mm | 0.208 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
