# Zoom lens, 5 elements, 39 to 68 mm, f/5 to 8.7

- lens: US5663838A/embodiment-1
- source: US5663838A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 68
- f_number: 5 to 8.7
- half_field_deg: 28.6 to 17.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 5
elements and 2 aspheric surfaces. The focal length is 39 to 68 mm at f/5 to 8.7, with a half field
of 28.6 to 17.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.9 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 |
|---|---|---|---|---|---|
| 1 | 39 | 5 | 28.6 | 14.64 | 13.625074 |
| 2 | 50 | 6.4 | 23.3 | 9.85 | 26.214406 |
| 3 | 68 | 8.7 | 17.7 | 5.37 | 46.753232 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -74.114 | 1.49 | 1.62004 / 36.3 | element 1 |
| 2 | 74.114 | 0.83 | air |  |
| 3 | 33.79 | 1.59 | 1.58547 / 29.9 | element 2, asphere |
| 4 | 23.944 | 3.16 | air |  |
| 5 | 36.069 | 5.98 | 1.48749 / 70.2 | element 3 |
| 6 | -12.034 | d6 | air |  |
| 7 | -50.676 | 3.49 | 1.58547 / 29.9 | element 4, asphere |
| 8 | -18.613 | 3.36 | air |  |
| 9 | -10.575 | 1.69 | 1.62588 / 35.7 | element 5 |
| 10 | -167.473 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -1.4549E-04 | -1.3584E-06 | 0 |
| 7 | 0 | 4.5059E-05 | 1.4838E-07 | 2.9408E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.62 | mm | 0.0545 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 26.2 | mm | 0.105 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 46.72 | mm | 0.187 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
