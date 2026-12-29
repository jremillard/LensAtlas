# Miniature camera lens, 6 elements, 3.707 mm, f/2.2

- lens: US9285568B2/example-6
- source: US9285568B2
- example: Example 6, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.707
- f_number: 2.2
- half_field_deg: 38.09
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SONY CORPORATION from the patent "Image pickup lens and image pickup
unit". It has 6 elements and 10 aspheric surfaces. The focal length is 3.707 mm at f/2.2, with a
half field of 38.09 degrees.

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
- Half field: 38.09 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.61 | 0.342 | 1.5346 / 56.27 | element 1, asphere |
| 2 | 5.031 | 0.12 | air |  |
| 3 | 10.993 | 0.36 | 1.5346 / 56.27 | element 2 |
| 4 | -12.516 | 0.134 | air | asphere |
| 5 | -169.966 | 0.355 | 1.6349 / 23.89 | element 3, asphere |
| 6 | 3.772 | 0.4 | air | asphere |
| 7 | 12.093 | 0.4 | 1.6349 / 23.89 | element 4, asphere |
| 8 | 6.045 | 0.22 | air | asphere |
| 9 | 3.363 | 0.533 | 1.5346 / 56.27 | element 5, asphere |
| 10 | -2.1 | 0.488 | air | asphere |
| 11 | -3.288 | 0.41 | 1.5346 / 56.27 | element 6, asphere |
| 12 | 2.121 | 0.21 | air | asphere |
| 13 | infinity | 0.1 | 1.5168 / 64.19 |  |
| 14 | infinity | 0.487 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.316839 | 0 | -1.87195E-02 | 0 | 1.66215E-02 | 0 | -9.00208E-02 | 0 |
| 4 | 0 | 0 | -7.39562E-02 | 0 | -2.44559E-03 | 0 | -6.95832E-02 | 0 |
| 5 | 13.014 | 2.0132E-02 | -1.70256E-01 | -1.22442E-01 | 7.69139E-01 | -1.49805E+00 | 1.35601E+00 | -5.21483E-01 |
| 6 | 0 | -1.05266E-02 | -2.10485E-02 | -3.95751E-02 | 1.55226E-02 | 9.30648E-02 | 4.53559E-02 | -2.2231E-01 |
| 7 | 23.746 | -8.9307E-03 | -7.19393E-02 | -6.98861E-02 | 1.28727E-01 | 9.55778E-02 | -3.00233E-01 | 2.34204E-01 |
| 8 | 0 | -2.233E-02 | -1.95224E-01 | 1.13223E-01 | -4.5551E-02 | -1.04701E-02 | 3.68069E-02 | 1.25149E-02 |
| 9 | 0 | -4.635E-02 | -5.47484E-02 | 6.76946E-02 | -6.80409E-02 | -1.52268E-03 | 1.29869E-02 | 1.20921E-02 |
| 10 | 0 | -3.37077E-02 | 1.43402E-01 | 1.06457E-02 | -2.80281E-02 | -3.20247E-03 | 1.47781E-03 | 1.27412E-03 |
| 11 | -0.689277 | -1.1174E-01 | 2.43653E-02 | 3.28991E-02 | 7.2383E-03 | -3.80416E-03 | -1.84683E-03 | -1.73216E-04 |
| 12 | -72.6036 | 2.59711E-01 | -4.27961E-01 | 2.67626E-01 | -6.35521E-02 | -4.77459E-03 | 3.18819E-03 | 2.64097E-04 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 1 | 1.14102E-01 | 0 | -7.75791E-02 |
| 4 | 7.59247E-02 | 0 | -4.465E-02 |
| 5 | 5.96035E-02 | 0 | 0 |
| 6 | 1.41687E-01 | 0 | 0 |
| 7 | -6.9244E-02 | 0 | 0 |
| 8 | -1.52068E-02 | 0 | 0 |
| 9 | -4.50573E-03 | -3.32128E-03 | 1.10161E-03 |
| 10 | 3.55114E-04 | -1.7031E-04 | -5.93866E-05 |
| 11 | 2.34755E-04 | 0 | 0 |
| 12 | -1.19845E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.707 | mm | 0.0148 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
