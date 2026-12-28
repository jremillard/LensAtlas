# Camera lens, 7 elements, 10.88 mm, f/2.1

- lens: US9448386B2/example-3
- source: US9448386B2
- example: Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.88
- f_number: 2.1
- half_field_deg: 28.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 7 elements and 14
aspheric surfaces. The focal length is 10.88 mm at f/2.1, with a half field of 28.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.3 | 2.43 | 1.5346 / 56.1 | element 1, asphere |
| 2 | -311.769 | 0.049 | air | stop, asphere |
| 3 | 15.636 | 0.296 | 1.6355 / 24 | element 2, asphere |
| 4 | 4.847 | 0.134 | air | asphere |
| 5 | 8.086 | 0.541 | 1.5346 / 56.1 | element 3, asphere |
| 6 | 17.887 | 1.152 | air | asphere |
| 7 | -3.268 | 0.492 | 1.6355 / 24 | element 4, asphere |
| 8 | -3.911 | 0.05 | air | asphere |
| 9 | -10.323 | 2.024 | 1.6355 / 24 | element 5, asphere |
| 10 | -17.42 | 0.409 | air | asphere |
| 11 | 8.927 | 0.646 | 1.5346 / 56.1 | element 6, asphere |
| 12 | 10.432 | 0.7 | air | asphere |
| 13 | 13.148 | 0.76 | 1.6355 / 24 | element 7, asphere |
| 14 | 5.511 | 0.44 | air | asphere |
| 15 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 16 | infinity | 1.131 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.038E-03 | 3.43E-04 | -8.024E-05 | 6.292E-06 | 2.127E-07 | -5.376E-08 | -5.718E-10 |
| 2 | 0 | 1.842E-02 | -1.448E-02 | 5.161E-03 | -9.132E-04 | 5.236E-05 | 5.824E-06 | -7.112E-07 |
| 3 | 0 | 1.704E-02 | -2.025E-02 | 7.416E-03 | -1.305E-03 | 9.57E-05 | 1.656E-06 | -4.532E-07 |
| 4 | 0 | 6.821E-03 | -1.205E-02 | 3.471E-03 | -3.456E-04 | 3.834E-06 | 1.155E-07 | 2.306E-07 |
| 5 | 0 | 4.042E-03 | -4.732E-03 | 1.319E-03 | -1.148E-04 | 1.088E-06 | 1.034E-06 | -3.437E-08 |
| 6 | 0 | -4.938E-03 | 1.613E-04 | 9.595E-04 | -3.361E-04 | 2.67E-05 | 4.836E-06 | -1.031E-06 |
| 7 | 0 | -8.177E-03 | 1.125E-03 | -9.875E-05 | -4.778E-05 | -1.854E-05 | 1.3E-06 | 4.278E-07 |
| 8 | 0 | -8.574E-03 | 1.865E-03 | -1.597E-04 | -1.638E-05 | -3.099E-06 | -1.833E-06 | 7.218E-07 |
| 9 | 0 | -7.66E-03 | -5.036E-04 | -4.274E-06 | -2.335E-05 | -1.854E-06 | 2.96E-07 | 3.958E-08 |
| 10 | 0 | -4.613E-03 | -1.808E-04 | 6.17E-05 | -3.871E-06 | 1.859E-07 | -1.096E-09 | -4.257E-10 |
| 11 | 0 | -1.11E-02 | 4.474E-05 | 9.432E-06 | 7.902E-07 | 1.87E-09 | 3.984E-10 | -1.193E-10 |
| 12 | 0 | -7.493E-03 | -2.431E-04 | 3.817E-05 | -1.743E-06 | 3.133E-08 | 2.16E-10 | 5.987E-12 |
| 13 | 0 | -1.939E-02 | 1.379E-03 | -3.268E-05 | -5.612E-09 | 5.547E-09 | 7.726E-12 | 1.206E-12 |
| 14 | -16.61 | -1.191E-02 | 6.454E-04 | -1.707E-05 | 2.452E-07 | 1.012E-08 | -6.891E-10 | 1.006E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.88 | mm | 0.0435 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
