# Miniature camera lens, 3 elements, 3.39 mm, f/2.84

- lens: US8558939B2/example-7
- source: US8558939B2
- example: Example 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.39
- f_number: 2.84
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Advanced Layers, Inc. from the patent "Image pickup lens
and image pickup apparatus". It has 3 elements and 6 aspheric surfaces. The focal length is 3.39 mm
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
| 3 | 1.031 | 0.71 | 1.5691 / 71.3 | element 1, asphere |
| 4 | 1.981 | 0.39 | air | asphere |
| 5 | -2.569 | 0.55 | 1.8136 / 25.7 | element 2, asphere |
| 6 | -2.808 | 0.65 | air | asphere |
| 7 | 3.252 | 0.56 | 1.5831 / 59.4 | element 3, asphere |
| 8 | 1.795 | 0.2 | air | asphere |
| 9 | infinity | 0.15 | 1.5163 / 64.1 |  |
| 10 | infinity | 0.1 | air |  |
| 11 | infinity | 0.5 | 1.4714 / 65.2 |  |
| 12 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.13449 | 3.9886E-02 | 6.6366E-02 | -1.8976E-02 | 1.9128E-01 | -2.9826E-02 | 7.624E-02 | 0 |
| 4 | 7.4687 | 2.7397E-02 | 7.8392E-03 | 1.9742E-01 | -2.8319E-01 | -4.919E-01 | 5.9938E+00 | 0 |
| 5 | -26.102 | -3.3539E-01 | 2.7367E-01 | -2.7429E-01 | -3.3272E-01 | -1.0195E+00 | 3.5232E+00 | -2.7483E+00 |
| 6 | 2.3386 | -7.469E-02 | 1.1859E-01 | -4.7898E-02 | -1.9613E-02 | 1.6142E-02 | 9.6339E-02 | -7.4998E-02 |
| 7 | -50 | -1.6272E-01 | 3.7221E-02 | -2.6682E-03 | 1.786E-03 | 2.6062E-04 | -1.8932E-04 | -7.9133E-06 |
| 8 | -11.1 | -9.3971E-02 | 2.3628E-02 | -1.1736E-02 | 2.2421E-03 | 1.5579E-04 | -1.2433E-04 | 1.5264E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.39 | mm | 0.0136 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.1 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Image height 2.24 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
