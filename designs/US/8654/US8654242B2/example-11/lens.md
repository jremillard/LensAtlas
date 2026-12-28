# Miniature camera lens, 5 elements, 3.833 mm, f/2.8

- lens: US8654242B2/example-11
- source: US8654242B2
- example: Numerical Example 11, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.833
- f_number: 2.8
- half_field_deg: 37.71
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Single-focus optical system,
image pickup device, and digital apparatus". It has 5 elements and 10 aspheric surfaces. The focal
length is 3.833 mm at f/2.8, with a half field of 37.71 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.714 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.03 | air | stop |
| 2 | 1.934 | 0.525 | 1.5447 / 56.15 | element 1, asphere |
| 3 | -37.008 | 0.05 | air | asphere |
| 4 | 3.471 | 0.339 | 1.632 / 23.41 | element 2, asphere |
| 5 | 1.56 | 0.6 | air | asphere |
| 6 | 9.014 | 1.111 | 1.48749 / 70.24 | element 3, asphere |
| 7 | -2.214 | 0.2 | air | asphere |
| 8 | -1.779 | 0.6 | 1.5447 / 56.15 | element 4, asphere |
| 9 | -0.844 | 0.067 | air | asphere |
| 10 | 10.678 | 0.5 | 1.5447 / 56.15 | element 5, asphere |
| 11 | 0.762 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.306 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.3623 | 6.7071E-03 | 5.5178E-02 | -8.7357E-02 | 5.8796E-02 | 2.0291E-01 | -2.4518E-01 |
| 3 | -30 | 6.625E-02 | 2.7503E-02 | -2.0705E-02 | 2.0094E-01 | -1.7169E-01 | 1.016E-02 |
| 4 | 2.7059 | -5.8637E-02 | 7.7823E-03 | 5.8925E-02 | 1.3294E-02 | -8.7425E-02 | 3.4352E-02 |
| 5 | -3.2629 | -1.4587E-03 | 2.8697E-02 | -2.6139E-02 | 4.8164E-02 | -4.9823E-02 | 1.9406E-02 |
| 6 | 17.979 | 3.4082E-05 | -1.995E-02 | 1.3353E-02 | -4.0239E-03 | 3.191E-04 | 5.6205E-05 |
| 7 | -0.28581 | 5.7976E-03 | -4.9262E-03 | 3.0226E-04 | 1.6568E-03 | -1.1105E-03 | 2.6265E-04 |
| 8 | -0.14556 | 1.8984E-02 | 2.1329E-02 | 3.208E-03 | -2.2272E-03 | -1.4804E-05 | 1.0671E-04 |
| 9 | -4.2877 | -9.6319E-02 | 5.441E-02 | -9.2792E-03 | 1.4697E-03 | -3.2499E-04 | 3.0592E-05 |
| 10 | -30 | -1.1169E-01 | 1.7419E-02 | 1.7969E-03 | -8.6342E-04 | 2.1733E-04 | -2.5652E-05 |
| 11 | -5.155 | -5.7994E-02 | 1.7237E-02 | -4.2663E-03 | 6.3222E-04 | -4.4364E-05 | 9.3895E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.833 | mm | 0.0153 | printed | TABLE-US-00011 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.102 | mm | 0.006 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
