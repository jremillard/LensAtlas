# Miniature camera lens, 3 elements, 3.74 mm, f/2.88

- lens: US8558939B2/example-9
- source: US8558939B2
- example: Example 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.74
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Advanced Layers, Inc. from the patent "Image pickup lens
and image pickup apparatus". It has 3 elements and 6 aspheric surfaces. The focal length is 3.74 mm
at f/2.88.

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
| 2 | infinity | -0.23 | air | stop |
| 3 | 1.031 | 0.76 | 1.5831 / 59.4 | element 1, asphere |
| 4 | 1.815 | 0.39 | air | asphere |
| 5 | -6.508 | 0.55 | 1.8136 / 25.7 | element 2, asphere |
| 6 | 100 | 0.44 | air | asphere |
| 7 | 3.804 | 0.81 | 1.5831 / 59.4 | element 3, asphere |
| 8 | 3.046 | 0.16 | air | asphere |
| 9 | infinity | 0.21 | 1.5163 / 64.1 |  |
| 10 | infinity | 0.18 | air |  |
| 11 | infinity | 0.5 | 1.4714 / 65.2 |  |
| 12 | infinity | 0.11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.083742 | 2.882E-02 | 3.5302E-02 | 1.0084E-02 | 2.1654E-01 | -3.5497E-01 | 3.7766E-01 | 0 |
| 4 | 6.5516 | -1.0869E-04 | 7.4388E-02 | -6.9925E-02 | 1.3838E-01 | -8.3688E-01 | 5.2217E+00 | 0 |
| 5 | 1.0808 | -1.4007E-01 | -2.3281E-02 | -2.0583E-01 | 9.6312E-01 | -1.7639E+00 | -3.3155E+00 | 7.9428E+00 |
| 6 | 50 | -1.1323E-01 | 1.2099E-01 | -1.2418E-02 | -6.73E-02 | -1.1616E-02 | 1.1705E-01 | -6.5573E-02 |
| 7 | -45.758 | -1.3068E-01 | 3.5225E-02 | -2.8495E-03 | 1.4438E-03 | 1.0222E-03 | -5.7854E-04 | 2.6718E-05 |
| 8 | -8.1991 | -1.0799E-01 | 3.159E-02 | -1.1586E-02 | 1.3679E-03 | 3.0087E-04 | -1.1763E-04 | 1.259E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.74 | mm | 0.015 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.11 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Image height 2.24 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
