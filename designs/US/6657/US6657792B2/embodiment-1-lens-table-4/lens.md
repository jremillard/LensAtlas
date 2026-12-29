# Zoom lens, 8 elements, 39 mm, f/5

- lens: US6657792B2/embodiment-1-lens-table-4
- source: US6657792B2
- example: Embodiment 1 lens table 4, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 39
- f_number: 5
- half_field_deg: 28.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Corporation from the patent "Zoom lens system". It has 8 elements and 3
aspheric surfaces. The focal length is 39 mm at f/5, with a half field of 28.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -23.981 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | -38.181 | 0.1 | air |  |
| 3 | 39.917 | 3 | 1.618 / 63.4 | element 2 |
| 4 | -50.453 | 2.5 | air |  |
| 5 | -27.082 | 1 | 1.804 / 46.6 | element 3 |
| 6 | 11.869 | 2.62 | 1.84666 / 23.8 | element 4 |
| 7 | 36.166 | 4 | air |  |
| 8 | 13.099 | 1 | 1.84666 / 23.8 | element 5 |
| 9 | 8.712 | 5.1 | 1.58913 / 61.2 | element 6 |
| 10 | -21.741 | 16.15 | air | asphere |
| 11 | 135.888 | 2.9 | 1.58547 / 29.9 | element 7, asphere |
| 12 | -39.004 | 3.47 | air | asphere |
| 13 | -10.128 | 1.5 | 1.72916 / 54.7 | element 8 |
| 14 | 266.244 | 9.478611 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | 7.7245E-05 | -2.1237E-07 | 0 |
| 11 | 0 | 3.9287E-05 | -1.141E-06 | 1.2382E-08 |
| 12 | 0 | -7.32E-05 | -7.7701E-07 | -6.145E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 39 | mm | 0.156 | printed | lens table of Embodiment 1 lens table 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 9.48 | mm | 0.0379 | printed | lens table of Embodiment 1 lens table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
