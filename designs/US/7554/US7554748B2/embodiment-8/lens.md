# Zoom lens, 4 elements, 4.5 to 9 mm, f/3.2 to 5

- lens: US7554748B2/embodiment-8
- source: US7554748B2
- example: Embodiment 8, TABLE-US-00023 in text.md
- type: zoom lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.5 to 9
- f_number: 3.2 to 5
- half_field_deg: 32 to 17.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tsinghua University from the patent "Zoom lens system". It has 4 elements and 8
aspheric surfaces. The focal length is 4.5 to 9 mm at f/3.2 to 5, with a half field of 32 to 17.5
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
| 1 | 4.5 | 3.2 | 32 | 4.76 | 4.84 |
| 2 | 6.75 | 4.1 | 22.5 | 2.05 | 6.37 |
| 3 | 9 | 5 | 17.5 | 0.7 | 7.9 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -21.628 | 0.4 | 1.6583 / 57.26 | element 1, asphere |
| 2 | 4.137 | 1.03 | air | asphere |
| 3 | 4.686 | 0.49 | 1.80518 / 25.36 | element 2, asphere |
| 4 | 6.332 | d4 | air | asphere |
| 5 | infinity | 0.4 | air | stop |
| 6 | 2.242 | 1.54 | 1.65113 / 55.89 | element 3, asphere |
| 7 | -10.049 | 0.24 | air | asphere |
| 8 | -3.334 | 0.4 | 1.84666 / 23.62 | element 4, asphere |
| 9 | -18.833 | d9 | air | asphere |
| 10 | infinity | 0.4 | 1.52308 / 58.57 |  |
| 11 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.15675E-02 | -1.16425E-04 | -3.24721E-05 | 0 |
| 2 | 0 | 7.47586E-04 | 3.00777E-03 | -1.37112E-04 | 0 |
| 3 | 0 | -3.50463E-02 | -5.53384E-04 | 3.35231E-04 | -1.33377E-05 |
| 4 | 0 | -3.23489E-02 | 3.34311E-04 | 2.88355E-04 | -2.43154E-05 |
| 6 | 0 | -2.09496E-03 | 8.67809E-04 | -2.62228E-04 | 0 |
| 7 | 0 | 2.32639E-02 | -3.93391E-03 | -1.51304E-03 | 0 |
| 8 | 0 | 1.1557E-01 | -4.823E-02 | 1.327E-02 | -3.08836E-03 |
| 9 | 0 | 1.0723E-01 | -2.475E-02 | 7.96645E-03 | -9.37044E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5 | mm | 0.051 | printed | TABLE-US-00023 or the text next to it |
| f_2 | focal length | position 2 | 6.75 | mm | 0.027 | printed | TABLE-US-00023 or the text next to it |
| f_3 | focal length | position 3 | 9 | mm | 0.051 | printed | TABLE-US-00023 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: positions,
  thicknesses.
