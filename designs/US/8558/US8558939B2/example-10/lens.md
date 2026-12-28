# Miniature camera lens, 3 elements, 3.73 mm, f/2.83

- lens: US8558939B2/example-10
- source: US8558939B2
- example: Example 10, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.73
- f_number: 2.83
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Advanced Layers, Inc. from the patent "Image pickup lens
and image pickup apparatus". It has 3 elements and 6 aspheric surfaces. The focal length is 3.73 mm
at f/2.83.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 2 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air |  |
| 2 | infinity | -0.19 | air | stop |
| 3 | 1.206 | 0.68 | 1.5831 / 59.4 | element 1, asphere |
| 4 | 3.827 | 0.47 | air | asphere |
| 5 | -1.729 | 0.55 | 1.8136 / 25.7 | element 2, asphere |
| 6 | -1.973 | 0.68 | air | asphere |
| 7 | -1004.41 | 0.67 | 1.5831 / 59.4 | element 3, asphere |
| 8 | 2.909 | 0.16 | air | asphere |
| 9 | infinity | 0.21 | 1.5163 / 64.1 |  |
| 10 | infinity | 0.18 | air |  |
| 11 | infinity | 0.5 | 1.4714 / 65.2 |  |
| 12 | infinity | 0.11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0.28959 | -1.7591E-02 | 7.7145E-02 | -4.4389E-01 | 1.3796E+00 | -2.2317E+00 | 1.4565E+00 | 0 |
| 4 | -3.8099 | 2.5962E-02 | 2.5384E-01 | -1.6313E+00 | 6.0109E+00 | -1.0689E+01 | 7.1748E+00 | 0 |
| 5 | -1.0734 | -4.7904E-02 | -2.2624E-01 | 1.6186E+00 | -4.3041E+00 | 3.9289E+00 | 2.6505E+00 | -6.679E+00 |
| 6 | -13.882 | -1.8659E-01 | 3.2159E-01 | -2.2103E-01 | 2.3968E-01 | -9.4366E-02 | -3.7659E-02 | 3.1613E-02 |
| 7 | 50 | -1.6988E-01 | 4.9367E-02 | 1.1698E-02 | -1.3399E-02 | 1.3161E-03 | 2.537E-03 | -7.1366E-04 |
| 8 | -1.2842 | -1.601E-01 | 6.2002E-02 | -2.3888E-02 | 3.9668E-03 | 5.0295E-04 | -3.3471E-04 | 4.0185E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.73 | mm | 0.0149 | printed | TABLE-US-00010 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.11 | mm | 0.006 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Image height 2.24 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
- **Doubtful value** `bf` (calculated 0.116363): fB printed to two decimals as a design value;
  paraxial focus of the printed table is 0.1164.
