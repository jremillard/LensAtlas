# Miniature camera lens, 6 elements, 3.907 mm, f/2.2

- lens: US9285568B2/example-13
- source: US9285568B2
- example: Example 13, TABLE-US-00025 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.907
- f_number: 2.2
- half_field_deg: 36.15
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SONY CORPORATION from the patent "Image pickup lens and image pickup
unit". It has 6 elements and 12 aspheric surfaces. The focal length is 3.907 mm at f/2.2, with a
half field of 36.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1. The patent lists the stop in front of it and prints no distance.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.036 | 0.617 | 1.5305 / 55.7 | element 1, asphere |
| 2 | -19.698 | 0.04 | air | asphere |
| 3 | -10.584 | 0.636 | 1.697 / 55.5 | element 2, asphere |
| 4 | -2.219 | 0.04 | air | asphere |
| 5 | -54.977 | 0.2 | 1.6504 / 21.54 | element 3, asphere |
| 6 | 2.201 | 0.46 | air | asphere |
| 7 | -2.193 | 0.284 | 1.5305 / 55.7 | element 4, asphere |
| 8 | -3.111 | 0.04 | air | asphere |
| 9 | 3.415 | 0.4 | 1.6504 / 21.54 | element 5, asphere |
| 10 | 8.673 | 0.845 | air | asphere |
| 11 | 2.264 | 0.4 | 1.5305 / 55.7 | element 6, asphere |
| 12 | 1.073 | 0.198 | air | asphere |
| 13 | infinity | 0.11 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.41 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -3.92312 | 1.43454E-02 | -4.9417E-02 | -1.66782E-02 | -7.63018E-03 | 0 |
| 2 | 30 | -2.14634E-03 | -6.25718E-02 | 1.85217E-02 | -1.20153E-02 | 0 |
| 3 | 30 | 8.14131E-02 | -1.73096E-02 | 3.56222E-02 | -2.15312E-02 | 0 |
| 4 | -26.6702 | -2.7994E-02 | 2.81998E-02 | -3.5318E-03 | -2.36888E-02 | 8.84415E-03 |
| 5 | 28.9344 | -6.77694E-02 | -1.46951E-02 | 3.28813E-02 | -1.29543E-02 | 6.5932E-03 |
| 6 | -30 | -3.28588E-03 | -1.34658E-02 | 4.20583E-02 | -8.16493E-03 | 1.21856E-02 |
| 7 | -4.76179 | 1.74541E-02 | 2.04075E-02 | -9.25825E-03 | 1.40868E-02 | -4.95426E-03 |
| 8 | 0.977771 | 2.54669E-03 | 5.64376E-02 | 2.08136E-03 | 1.67207E-03 | -3.51698E-03 |
| 9 | -12.2708 | -3.88474E-02 | 1.62956E-02 | -5.64439E-03 | 2.33083E-03 | -7.04525E-04 |
| 10 | -30 | -1.48634E-02 | -9.56957E-03 | 8.11631E-03 | -1.95816E-03 | 2.38205E-05 |
| 11 | -30 | -2.23193E-01 | 4.72656E-02 | 3.71893E-03 | -3.50924E-03 | 4.79009E-04 |
| 12 | -7.24057 | -9.80454E-02 | 2.77524E-02 | -6.45708E-03 | 9.90447E-04 | -8.08914E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.907 | mm | 0.0156 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
