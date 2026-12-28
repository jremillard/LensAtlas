# Miniature camera lens, 6 elements, 7.498 mm, f/1.87

- lens: US9411130B2/embodiment-1
- source: US9411130B2
- example: Embodiment 1, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.498
- f_number: 1.87
- half_field_deg: 33.29
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Photographing lens and
electronic apparatus". It has 6 elements and 12 aspheric surfaces. The focal length is 7.498 mm at
f/1.87, with a half field of 33.29 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.29 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.667 | 1.19 | 1.53113 / 55.75 | element 1, asphere |
| 2 | -80.507 | 0.1 | air | asphere |
| 3 | infinity | 0.132 | air | stop |
| 4 | 4.798 | 0.59 | 1.65055 / 21.53 | element 2, asphere |
| 5 | 2.563 | 0.555 | air | asphere |
| 6 | 6.76 | 0.79 | 1.53113 / 55.75 | element 3, asphere |
| 7 | 8.865 | 0.359 | air | asphere |
| 8 | 6.961 | 0.6 | 1.65055 / 21.53 | element 4, asphere |
| 9 | 7.026 | 0.619 | air | asphere |
| 10 | 75.695 | 1.48 | 1.53113 / 55.75 | element 5, asphere |
| 11 | -1.898 | 0.389 | air | asphere |
| 12 | -10.713 | 0.58 | 1.53113 / 55.75 | element 6, asphere |
| 13 | 2.024 | 0.617 | air | asphere |
| 14 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -6.204E-05 | -2.657E-04 | 4.307E-05 | -8.312E-06 | 0 |
| 2 | 0 | -1.251E-04 | 8.686E-04 | -2.165E-04 | 1.357E-05 | 0 |
| 4 | 0 | -1.678E-02 | 4.453E-03 | -6.996E-04 | 4.607E-05 | 0 |
| 5 | 0 | -2.504E-02 | 4.53E-03 | -6.508E-04 | 3.205E-05 | 0 |
| 6 | 0 | -5.398E-03 | 4.154E-04 | -2.368E-04 | 6.189E-05 | 0 |
| 7 | 0 | -1.484E-02 | 2.35E-03 | -5.439E-04 | 6.122E-05 | 0 |
| 8 | 0 | -2.657E-02 | 1.627E-03 | 2.532E-04 | -3.077E-05 | 0 |
| 9 | 0 | -2.144E-02 | 1.133E-03 | 1.173E-04 | -9.377E-06 | 0 |
| 10 | 0 | -4.398E-03 | 2.695E-04 | -3.881E-05 | -2.918E-06 | 0 |
| 11 | -5.22 | -9.87E-03 | 2.289E-03 | -1.138E-04 | -1.438E-06 | 0 |
| 12 | 0.0175 | -1.266E-02 | 1.817E-03 | -7.123E-05 | 3.204E-07 | 0 |
| 13 | -8.679 | -1.155E-02 | 1.286E-03 | -1.071E-04 | 4.861E-06 | -9.3E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.498 | mm | 0.03 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 33.29 deg | 4.9 | mm | 0.098 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
