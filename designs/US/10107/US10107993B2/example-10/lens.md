# Wide-angle lens, 5 elements, 0.7 mm, f/2.74

- lens: US10107993B2/example-10
- source: US10107993B2
- example: Example 10, TABLE-US-00010 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.7
- f_number: 2.74
- half_field_deg: 100
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Wide-angle optical system and image pickup
apparatus using the same". It has 5 elements and 8 aspheric surfaces. The focal length is 0.7 mm at
f/2.74, with a half field of 100 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 100 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19 | 0.9 | 1.883 / 40.76 | element 1 |
| 2 | 5.663 | 4.31 | air |  |
| 3 | 28.394 | 1.53 | 1.5255 / 55.2 | element 2, asphere |
| 4 | 1.309 | 1.97 | air | asphere |
| 5 | 6.083 | 2.16 | 1.61441 / 25.11 | element 3, asphere |
| 6 | -4.289 | 1.69 | air | asphere |
| 7 | infinity | 0.11 | air | stop |
| 8 | 3.488 | 1.62 | 1.5255 / 55.2 | element 4, asphere |
| 9 | -0.813 | 0.1 | air | asphere |
| 10 | -1.119 | 0.5 | 1.61441 / 25.11 | element 5, asphere |
| 11 | -2.77 | 0.4 | air | asphere |
| 12 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.5 | air |  |
| 14 | infinity | 0.4 | 1.54429 / 69.85 |  |
| 15 | infinity | 0.11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.19909E-02 | -1.83652E-03 | 9.20249E-05 | -1.6163E-06 |
| 4 | -0.854 | 1.75517E-02 | -1.03019E-02 | 9.26201E-04 | -3.90454E-05 |
| 5 | 0 | -4.63397E-04 | 2.90018E-03 | -2.92313E-04 | -3.23995E-07 |
| 6 | 0 | 1.31252E-02 | 4.55045E-04 | -1.11808E-04 | 1.63501E-06 |
| 8 | 0 | -3.87854E-02 | -2.21237E-02 | -1.12268E-04 | -1.62412E-01 |
| 9 | -0.719 | 1.42583E-01 | -1.15221E-01 | 4.87687E-02 | -3.81795E-02 |
| 10 | 0 | 2.21906E-02 | -1.06222E-01 | 7.86827E-03 | 4.72639E-02 |
| 11 | 2.57 | -1.6193E-02 | -2.8323E-02 | 2.19284E-02 | 8.254E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.7 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Image height 1.904 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
