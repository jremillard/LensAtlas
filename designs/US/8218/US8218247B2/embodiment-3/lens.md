# Zoom lens, 6 elements, 4.41 to 20.76 mm, f/2.91 to 6.04

- lens: US8218247B2/embodiment-3
- source: US8218247B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.41 to 20.76
- f_number: 2.91 to 6.04
- half_field_deg: 43.95 to 10.51
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pickup device". It has 6
elements and 7 aspheric surfaces. The focal length is 4.41 to 20.76 mm at f/2.91 to 6.04, with a
half field of 43.95 to 10.51 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 4.41 | 2.91 | 43.95 | 17.281 | 2.7 | 3.078 |
| 2 | 9.57 | 4.26 | 22.07 | 6.513 | 8.898 | 2.499 |
| 3 | 20.76 | 6.04 | 10.51 | 1.3 | 20.45 | 1.9 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 143.068 | 1.05 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 6.195 | 1.78 | air | asphere |
| 3 | 9.0533 | 1.6 | 2.00178 / 19.3 | element 2, asphere |
| 4 | 14.8385 | d4 | air |  |
| 5 | infinity | 0.5 | air | stop |
| 6 | 5.286 | 1.85 | 1.62263 / 58.16 | element 3, asphere |
| 7 | -20.807 | 0.15 | air | asphere |
| 8 | 10.464 | 1.6 | 1.816 / 46.57 | element 4 |
| 9 | -8.772 | 0.45 | 1.68893 / 31.16 | element 5 |
| 10 | 3.502 | d10 | air |  |
| 11 | 83.694 | 1.65 | 1.5311 / 56 | element 6, asphere |
| 12 | -10.606 | d12 | air | asphere |
| 13 | infinity | 0.3 | 1.5168 / 41.98 |  |
| 14 | infinity | 0.72 | air |  |
| 15 | infinity | 0.5 | 1.56883 / 56.04 |  |
| 16 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.822E-04 | 1.4656E-05 | -2.7765E-07 | 1.9302E-09 |
| 2 | 0 | -4.4475E-04 | -9.8666E-06 | 5.0452E-07 | -1.6057E-08 |
| 3 | 0 | 9.0171E-05 | -1.1311E-05 | 2.0741E-07 | 0 |
| 6 | 0.70493 | -1.5239E-03 | -2.2633E-05 | -6.7622E-06 | 3.9616E-07 |
| 7 | -20 | 1.8609E-04 | 1.6987E-05 | -6.0053E-06 | 7.2228E-07 |
| 11 | -20.006 | 4.6835E-04 | -2.8527E-05 | 1.9644E-06 | 2.245E-08 |
| 12 | 3.4419 | 1.4612E-03 | -1.9691E-05 | -4.993E-07 | 1.5129E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.41 | mm | 0.0176 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 9.57 | mm | 0.0383 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 20.76 | mm | 0.083 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
