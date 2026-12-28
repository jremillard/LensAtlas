# Miniature camera lens, 3 elements, 3.74 mm, f/2.84

- lens: US8558939B2/example-1
- source: US8558939B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.74
- f_number: 2.84
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Advanced Layers, Inc. from the patent "Image pickup lens
and image pickup apparatus". It has 3 elements and 6 aspheric surfaces. The focal length is 3.74 mm
at f/2.84.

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
| 3 | 1.054 | 0.72 | 1.5802 / 56.3 | element 1, asphere |
| 4 | 2.027 | 0.39 | air | asphere |
| 5 | -3.116 | 0.55 | 1.8047 / 24.3 | element 2, asphere |
| 6 | -4.835 | 0.63 | air | asphere |
| 7 | 3.618 | 0.7 | 1.5802 / 56.3 | element 3, asphere |
| 8 | 2.161 | 0.19 | air | asphere |
| 9 | infinity | 0.15 | 1.5139 / 60.7 |  |
| 10 | infinity | 0.18 | air |  |
| 11 | infinity | 0.5 | 1.4692 / 61.7 |  |
| 12 | infinity | 0.12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.14294 | 3.8162E-02 | 6.317E-02 | -2.0792E-02 | 1.8432E-01 | -4.827E-02 | 9.4529E-02 | 0 |
| 4 | 8.0226 | 7.4974E-03 | 6.4686E-02 | 1.9354E-01 | -5.0703E-01 | -3.4529E-01 | 5.9938E+00 | 0 |
| 5 | -49.984 | -3.1608E-01 | 3.4755E-01 | -1.7102E-01 | -4.1506E-01 | -1.342E+00 | 5.0594E+00 | -2.7483E+00 |
| 6 | 1.6674 | -7.9727E-02 | 1.3899E-01 | -4.4057E-02 | -1.9369E-02 | 1.6993E-02 | 9.3716E-02 | -8.0329E-02 |
| 7 | -44.874 | -1.4756E-01 | 3.5194E-02 | -3.2262E-03 | 1.8592E-03 | 3.6658E-04 | -1.6039E-04 | -3.1846E-05 |
| 8 | -10.719 | -9.6568E-02 | 2.6771E-02 | -1.1261E-02 | 1.9879E-03 | 1.5579E-04 | -1.2433E-04 | 1.5264E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.74 | mm | 0.015 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.12 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Image height 2.24 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
- **Doubtful value** `bf` (calculated 0.111785): fB printed to two decimals as a design value;
  paraxial focus of the printed table is 0.1118.
