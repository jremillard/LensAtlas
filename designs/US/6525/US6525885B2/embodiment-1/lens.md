# Zoom lens, 13 elements, 7.51 to 12.5 mm, f/2.62 to 3.4

- lens: US6525885B2/embodiment-1
- source: US6525885B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.51 to 21.33
- f_number: 2.62 to 3.4
- half_field_deg: 32.8 to 12.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, camera and portable information
terminal device". It has 13 elements and 3 aspheric surfaces. The focal length is 7.51 to 21.33 mm
at f/2.62 to 3.4, with a half field of 32.8 to 12.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d18 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.51 | 2.62 | 32.8 | 1.4 | 11.19 | 5.805 | 4.935 | 6.311760 |
| 2 | 12.5 | not given | not given | 6.44 | 6.15 | 3.348 | 7.392 | 6.263492 |
| 3 | 21.33 | 3.4 | 12.6 | 11.48 | 1.11 | 1.644 | 9.096 | 6.169609 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.916 | 1.4 | 1.84666 / 23.78 | element 1 |
| 2 | 20.987 | 3.48 | 1.60311 / 60.69 | element 2 |
| 3 | 63.867 | 0.1 | air |  |
| 4 | 18.034 | 2.73 | 1.60311 / 60.69 | element 3 |
| 5 | 42.342 | d5 | air |  |
| 6 | 1000 | 0.04 | 1.50703 / 53.43 | element 4, asphere |
| 7 | 90.347 | 0.96 | 1.835 / 42.98 | element 5 |
| 8 | 6.327 | 2.96 | air |  |
| 9 | -20.914 | 1.04 | 1.62299 / 58.12 | element 6 |
| 10 | 7.694 | 5.57 | 1.834 / 37.34 | element 7 |
| 11 | -36.134 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 12.996 | 0.04 | 1.50703 / 53.43 | element 8, asphere |
| 14 | 14.036 | 3.45 | 1.58913 / 61.25 | element 9 |
| 15 | -21.51 | 0.1 | air |  |
| 16 | 11.861 | 3.27 | 1.7725 / 49.62 | element 10 |
| 17 | -31.3 | 0.81 | 1.76182 / 26.61 | element 11 |
| 18 | 7.074 | d18 | air |  |
| 19 | 13.968 | 3.23 | 1.5168 / 64.2 | element 12 |
| 20 | -39.144 | 0.04 | 1.50703 / 53.43 | element 13 |
| 21 | -32.145 | d21 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.5274E-04 | -1.32245E-06 | 1.09498E-08 | -4.24043E-11 |
| 13 | -6.26756 | 1.83557E-04 | -1.9103E-06 | -5.84921E-08 | 1.97434E-09 |
| 21 | 3.66661 | 1.65329E-04 | -2.65988E-06 | 8.32392E-08 | -1.47477E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.51 | mm | 0.03 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 12.5 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 21.33 | mm | 0.0853 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- `f_3` is 21.096 in the trace, printed 21.33 in the table of the spaces and 20.91 in the line above
  the lens table. `f_1` and `f_2` are 0.3 % longer than printed. No single misprint explains all
  three, so the table stays as printed.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
