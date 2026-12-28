# Zoom lens, 4 elements, 4.5 to 9 mm, f/2.8 to 4.6

- lens: US7554748B2/embodiment-5
- source: US7554748B2
- example: Embodiment 5, TABLE-US-00014 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.5 to 9
- f_number: 2.8 to 4.6
- half_field_deg: 32 to 17.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tsinghua University from the patent "Zoom lens system". It has 4 elements and 6
aspheric surfaces. The focal length is 4.5 to 9 mm at f/2.8 to 4.6, with a half field of 32 to 17.5
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 |
|---|---|---|---|---|---|
| 1 | 4.5 | 2.8 | 32 | 4.83 | 4.5 |
| 2 | 6.75 | 3.8 | 22.5 | 1.62 | 5.77 |
| 3 | 9 | 4.6 | 17.5 | 0.02 | 7.05 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.193 | 0.4 | 1.6968 / 55.41 | element 1, asphere |
| 2 | 2.919 | 1.06 | air | asphere |
| 3 | 5.876 | 0.67 | 1.58547 / 29.91 | element 2, asphere |
| 4 | 8.557 | d4 | air | asphere |
| 5 | infinity | 0.02 | air | stop |
| 6 | 2.281 | 1.19 | 1.64049 / 60.1 | element 3 |
| 7 | -8.001 | 0.28 | air |  |
| 8 | -1.861 | 0.66 | 1.58547 / 29.91 | element 4, asphere |
| 9 | -4.882 | d9 | air | asphere |
| 10 | infinity | 0.4 | 1.52308 / 58.57 |  |
| 11 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.83299E-05 | 7.62159E-07 | 8.57154E-08 | 3.54067E-08 |
| 2 | 0 | -3.5261E-05 | -4.26707E-06 | -2.12231E-08 | -9.57468E-09 |
| 3 | 0 | -4.83284E-03 | -1.01485E-03 | 2.20115E-04 | -3.75681E-05 |
| 4 | 0 | -9.2694204E-03 | 1.22739E-04 | -1.03784E-04 | -3.49025E-06 |
| 8 | 0 | 9.70847E-02 | -1.16739E-02 | 7.21052E-04 | 3.9258E-04 |
| 9 | 0 | 9.0023E-02 | -3.05674E-03 | 2.34376E-03 | 6.43948E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5 | mm | 0.051 | printed | TABLE-US-00014 or the text next to it |
| f_2 | focal length | position 2 | 6.75 | mm | 0.027 | printed | TABLE-US-00014 or the text next to it |
| f_3 | focal length | position 3 | 9 | mm | 0.051 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: positions,
  thicknesses.
