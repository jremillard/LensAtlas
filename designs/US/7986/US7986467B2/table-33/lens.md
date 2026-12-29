# Zoom lens, 6 elements, 4 to 11.43 mm, f/2.87 to 5.51

- lens: US7986467B2/table-33
- source: US7986467B2
- example: Table 33, TABLE-US-00033 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4 to 11.43
- f_number: 2.87 to 5.51
- half_field_deg: 30.7 to 10.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 6 elements
and 7 aspheric surfaces. The focal length is 4 to 11.43 mm at f/2.87 to 5.51, with a half field of
30.7 to 10.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7. The patent says that the rim of this lens on the object side is the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d6 | d10 |
|---|---|---|---|---|---|---|
| 1 | 4 | 2.87 | 30.7 | 1.1 | 7.37 | 3.27 |
| 2 | 6.76 | 3.84 | 17.9 | 2.85 | 3.08 | 5.81 |
| 3 | 11.43 | 5.51 | 10.95 | 1.1 | 0.5 | 10.14 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.181 | 5.7 | 1.834 / 37.3 | element 1, asphere |
| 2 | infinity | 0.2 | air |  |
| 3 | 9.818 | 1.36 | 1.583 / 30 | element 2 |
| 4 | -16.846 | d4 | air | asphere |
| 5 | -4.911 | 0.5 | 1.53 / 55.8 | element 3, asphere |
| 6 | -21.318 | d6 | air |  |
| 7 | 3.307 | 1.66 | 1.583 / 59.5 | element 4, asphere, stop |
| 8 | -5.118 | 0.4 | air | asphere |
| 9 | 8.392 | 1.4 | 1.821 / 24.1 | element 5 |
| 10 | 2.052 | d10 | air | asphere |
| 11 | -8.646 | 1.64 | 1.53 / 55.8 | element 6 |
| 12 | -2.915 | 1.1 | air | asphere |
| 13 | infinity | 0.5 | 1.517 / 64.2 |  |
| 14 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.039E-03 | -8.887E-07 | -3.715E-07 | 2.088E-08 |
| 4 | 0 | 1.239E-03 | -3.43E-05 | 6.164E-06 | -2.354E-07 |
| 5 | 0 | 9.231E-04 | -1.546E-05 | 7.963E-06 | -8.595E-07 |
| 7 | 0 | -3.313E-03 | 1.181E-05 | -8.27E-05 | 6.114E-06 |
| 8 | 0 | 9.738E-03 | -1.24E-03 | 9.281E-05 | 0 |
| 10 | 0 | -1.049E-02 | 1.307E-03 | 7.891E-04 | -5.764E-04 |
| 12 | 0 | 1.012E-02 | 3.173E-04 | -1.23E-04 | 1.883E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4 | mm | 0.051 | printed | TABLE-US-00033 or the text next to it |
| f_2 | focal length | position 2 | 6.76 | mm | 0.027 | printed | TABLE-US-00033 or the text next to it |
| f_3 | focal length | position 3 | 11.43 | mm | 0.0457 | printed | TABLE-US-00033 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
