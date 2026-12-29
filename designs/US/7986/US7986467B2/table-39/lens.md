# Zoom lens, 6 elements, 4.11 to 11.72 mm, f/2.85 to 5.54

- lens: US7986467B2/table-39
- source: US7986467B2
- example: Table 39, TABLE-US-00039 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.11 to 11.72
- f_number: 2.85 to 5.54
- half_field_deg: 30.1 to 10.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 6 elements
and 7 aspheric surfaces. The focal length is 4.11 to 11.72 mm at f/2.85 to 5.54, with a half field
of 30.1 to 10.9 degrees. The table gives 3 positions.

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
| 1 | 4.11 | 2.85 | 30.1 | 1.1 | 6.63 | 2.25 |
| 2 | 6.93 | 3.72 | 17.5 | 2.75 | 3.02 | 4.22 |
| 3 | 11.72 | 5.54 | 10.9 | 1.1 | 0.6 | 8.28 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.565 | 6.5 | 1.607 / 27 | element 1, asphere |
| 2 | infinity | 0.2 | air |  |
| 3 | 10.113 | 1.23 | 1.607 / 27 | element 2 |
| 4 | -26.073 | d4 | air | asphere |
| 5 | -5.6 | 0.5 | 1.53 / 55.8 | element 3, asphere |
| 6 | 31.04 | d6 | air |  |
| 7 | 2.929 | 1.79 | 1.583 / 59.5 | element 4, asphere, stop |
| 8 | -4.572 | 0.4 | air | asphere |
| 9 | 10.744 | 1.4 | 1.821 / 24.1 | element 5 |
| 10 | 1.915 | d10 | air | asphere |
| 11 | -12.918 | 1.49 | 1.53 / 55.8 | element 6 |
| 12 | -3.194 | 1 | air | asphere |
| 13 | infinity | 0.5 | 1.517 / 64.2 |  |
| 14 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.11E-03 | -2.487E-06 | 1.419E-07 | 0 |
| 4 | 0 | 5.569E-04 | 2.232E-06 | 1.494E-06 | -5.968E-08 |
| 5 | 0 | 8.231E-04 | 8.251E-05 | -1.808E-05 | 7.477E-07 |
| 7 | 0 | -2.222E-03 | 2.113E-04 | -2.06E-05 | 3.938E-05 |
| 8 | 0 | 1.892E-02 | -2.412E-03 | 7.053E-04 | 0 |
| 10 | 0 | -2.014E-02 | 5.164E-03 | -1.905E-03 | 1.342E-04 |
| 12 | 0 | 9.603E-03 | -6.825E-04 | 4.693E-05 | 3.043E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.11 | mm | 0.0164 | printed | TABLE-US-00039 or the text next to it |
| f_2 | focal length | position 2 | 6.93 | mm | 0.0277 | printed | TABLE-US-00039 or the text next to it |
| f_3 | focal length | position 3 | 11.72 | mm | 0.0469 | printed | TABLE-US-00039 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
