# Miniature camera lens, 5 elements, 4.16 mm, f/2.2

- lens: US9798116B2/example-4
- source: US9798116B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.16
- f_number: 2.2
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU., LTD. from the patent "Imaging lens composed of six optical
elements". It has 5 elements and 12 aspheric surfaces. The focal length is 4.16 mm at f/2.2, with a
half field of 36 degrees.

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
- Half field: 36.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.286 | air | stop |
| 2 | 1.65 | 0.521 | 1.544 / 55.57 | element 1, asphere |
| 3 | 7.066 | 0.111 | air | asphere |
| 4 | 2.822 | 0.231 | 1.639 / 23.23 | element 2, asphere |
| 5 | 1.779 | 0.458 | air | asphere |
| 6 | -17.526 | 0.398 | 1.544 / 55.57 | element 3, asphere |
| 7 | -2.62 | 0.43 | air | asphere |
| 8 | -0.804 | 0.266 | 1.639 / 23.23 | element 4, asphere |
| 9 | -1.18 | 0.02 | air | asphere |
| 10 | infinity | 0.2 | 1.535 / 55.66 | asphere |
| 11 | infinity | 0.02 | air | asphere |
| 12 | 1.792 | 1.159 | 1.544 / 55.57 | element 5, asphere |
| 13 | 1.864 | 0.54 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.535 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 3.354E-03 | 3.47E-02 | -5.526E-02 | -3.851E-03 | 9.69E-02 | -7.427E-02 | 0 |
| 3 | -7.475 | -7.819E-02 | 1.081E-01 | -8.402E-02 | -1.685E-02 | 4.309E-02 | -3.524E-02 | 0 |
| 4 | -20.94 | -1.256E-01 | 1.128E-01 | 1.636E-02 | -1.433E-01 | 4.47E-02 | 2.068E-02 | 0 |
| 5 | -8.011 | -4.335E-03 | 2.455E-02 | 1.38E-01 | -2.363E-01 | 1.597E-01 | -2.579E-02 | 0 |
| 6 | 0 | -1.037E-01 | -3.601E-02 | 4.126E-02 | -3.437E-03 | 2.051E-02 | 6.025E-02 | -4.566E-02 |
| 7 | 3.556 | -2.577E-02 | -4.613E-02 | 3.264E-02 | 4.496E-02 | -2.869E-03 | 1.378E-03 | 0 |
| 8 | -4.025 | -8.271E-02 | -1.035E-02 | 1.207E-01 | -4.711E-02 | -7.559E-03 | 3.198E-03 | 6.086E-04 |
| 9 | -0.724 | 1.085E-01 | -3.412E-02 | 2.249E-02 | 9.528E-03 | -3.216E-03 | -2.665E-03 | 7.748E-04 |
| 10 | 0 | -3.606E-03 | -1.727E-03 | 2.75E-04 | 0 | 0 | 0 | 0 |
| 11 | 0 | -2.031E-04 | 6.968E-04 | -2.901E-04 | 0 | 0 | 0 | 0 |
| 12 | -18.39 | -1.157E-01 | 6.678E-02 | -4.187E-02 | 2.106E-02 | -5.887E-03 | 8.236E-04 | -4.567E-05 |
| 13 | -8.627 | -4.818E-02 | 1.854E-02 | -7.614E-03 | 2.17E-03 | -3.844E-04 | 3.819E-05 | -1.593E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.16 | mm | 0.0166 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.27 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 36.0 deg | 3.06 | mm | 0.0612 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
