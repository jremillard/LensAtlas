# Zoom lens, 4 elements, 4.5 to 9 mm, f/3.1 to 4.6

- lens: US7554748B2/embodiment-9
- source: US7554748B2
- example: Embodiment 9, TABLE-US-00026 in text.md
- type: zoom lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.5 to 9
- f_number: 3.1 to 4.6
- half_field_deg: 32 to 17.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tsinghua University from the patent "Zoom lens system". It has 4 elements and 8
aspheric surfaces. The focal length is 4.5 to 9 mm at f/3.1 to 4.6, with a half field of 32 to 17.5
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
| 1 | 4.5 | 3.1 | 32 | 5.38 | 4.72 |
| 2 | 6.75 | 3.8 | 22.5 | 2.06 | 6.06 |
| 3 | 9 | 4.6 | 17.5 | 0.4 | 7.41 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.262 | 0.4 | 1.75397 / 52.43 | element 1, asphere |
| 2 | 2.852 | 0.96 | air | asphere |
| 3 | 4.796 | 0.78 | 1.58547 / 29.91 | element 2, asphere |
| 4 | 7.754 | d4 | air | asphere |
| 5 | infinity | 0.4 | air | stop |
| 6 | 2.378 | 1.49 | 1.64049 / 60.1 | element 3, asphere |
| 7 | -6.079 | 0.17 | air | asphere |
| 8 | -2.242 | 0.6 | 1.58547 / 29.91 | element 4, asphere |
| 9 | -14.286 | d9 | air | asphere |
| 10 | infinity | 0.4 | 1.52308 / 58.57 |  |
| 11 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 8.15509E-04 | -5.85306E-05 | -3.84747E-06 | 3.76894E-07 |
| 2 | 0 | -6.72645E-04 | 2.39301E-04 | -5.40018E-05 | 2.54959E-06 |
| 3 | 0 | -5.33959E-03 | -8.49194E-04 | 2.956397E-04 | -4.52691E-05 |
| 4 | 0 | -9.03369E-03 | 3.47341E-04 | -9.08912E-05 | -8.6698E-06 |
| 6 | 0 | -2.72684E-03 | 1.34701E-03 | -7.22203E-04 | 1.45704E-04 |
| 7 | 0 | 1.8702E-03 | 7.75791E-03 | -3.17591E-03 | 3.39316E-05 |
| 8 | 0 | 9.20738E-02 | -1.78235E-02 | 2.09071E-03 | -6.75376E-04 |
| 9 | 0 | 9.40175E-02 | -1.38981E-02 | 4.30161E-03 | -1.43722E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5 | mm | 0.051 | printed | TABLE-US-00026 or the text next to it |
| f_2 | focal length | position 2 | 6.75 | mm | 0.027 | printed | TABLE-US-00026 or the text next to it |
| f_3 | focal length | position 3 | 9 | mm | 0.051 | printed | TABLE-US-00026 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: positions,
  thicknesses.
