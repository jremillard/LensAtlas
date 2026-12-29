# Zoom lens, 6 elements, 3.71 to 10.58 mm, f/2.87 to 5.48

- lens: US7986467B2/table-1
- source: US7986467B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.71 to 10.58
- f_number: 2.87 to 5.48
- half_field_deg: 32.45 to 11.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 6 elements
and 5 aspheric surfaces. The focal length is 3.71 to 10.58 mm at f/2.87 to 5.48, with a half field
of 32.45 to 11.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9. The patent says that the rim of this lens on the object side is the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d8 | d12 |
|---|---|---|---|---|---|---|
| 1 | 3.71 | 2.87 | 32.45 | 1.1 | 7.02 | 3.18 |
| 2 | 6.25 | 3.83 | 19.25 | 2.76 | 2.92 | 5.62 |
| 3 | 10.58 | 5.48 | 11.75 | 1.1 | 0.5 | 9.7 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.919 | 0.6 | 1.834 / 37.3 | element 1 |
| 2 | 5.222 | 1.49 | air |  |
| 3 | infinity | 5.5 | 1.834 / 37.3 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 13.895 | 1.31 | 1.583 / 30 | element 2 |
| 6 | -16.389 | d6 | air | asphere |
| 7 | -8.395 | 0.5 | 1.53 / 55.8 | element 3 |
| 8 | 25.056 | d8 | air |  |
| 9 | 3.157 | 1.7 | 1.583 / 59.5 | element 4, asphere, stop |
| 10 | -5.035 | 0.4 | air | asphere |
| 11 | 12.237 | 1.4 | 1.821 / 24.1 | element 5 |
| 12 | 2.324 | d12 | air | asphere |
| 13 | -6.292 | 1.49 | 1.53 / 55.8 | element 6 |
| 14 | -2.95 | 1.1 | air | asphere |
| 15 | infinity | 0.5 | 1.517 / 64.2 |  |
| 16 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -4.399E-04 | -6.997E-06 | 1.971E-06 | -5.414E-08 |
| 9 | 0 | -2.412E-03 | 3.75E-05 | -5.207E-05 | 1.195E-05 |
| 10 | 0 | 1.191E-02 | -1.353E-03 | 1.823E-04 | 0 |
| 12 | 0 | -8.013E-03 | 1.503E-03 | 1.512E-03 | -5.761E-04 |
| 14 | 0 | 1.085E-02 | -1.928E-04 | -6.095E-05 | 1.471E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.71 | mm | 0.0148 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 6.25 | mm | 0.025 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 10.58 | mm | 0.0423 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
