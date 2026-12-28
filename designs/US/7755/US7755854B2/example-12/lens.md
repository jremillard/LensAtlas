# Miniature camera lens, 4 elements, 4 mm, f/2.88

- lens: US7755854B2/example-12
- source: US7755854B2
- example: Example 12, TABLE-US-00034 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4
- f_number: 2.88
- half_field_deg: 29.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup apparatus and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length
is 4 mm at f/2.88, with a half field of 29.8 degrees.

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
- Half field: 29.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air | stop |
| 2 | 1.871 | 0.8 | 1.5318 / 56 | element 1, asphere |
| 3 | -2.598 | 0.05 | air | asphere |
| 4 | 1439.436 | 0.4 | 1.583 / 30 | element 2, asphere |
| 5 | 1.565 | 0.5 | air | asphere |
| 6 | -9.869 | 0.8 | 1.5318 / 56 | element 3, asphere |
| 7 | -1.685 | 0.37 | air | asphere |
| 8 | -57.384 | 0.77 | 1.5318 / 56 | element 4, asphere |
| 9 | 1.775 | 0.4 | air | asphere |
| 10 | infinity | 0.1 | 1.5163 / 64.1 |  |
| 11 | infinity | 0.52 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.216222 | -1.76276E-02 | -1.13146E-02 | -2.78349E-02 | 0 | 0 |
| 3 | 4.4271 | 1.20064E-01 | -9.62069E-02 | 3.44467E-02 | 0 | 0 |
| 4 | -30 | -1.39393E-02 | 2.06359E-02 | -1.20054E-02 | 0 | 0 |
| 5 | -3.86511 | 4.10207E-03 | 1.01326E-01 | -4.00175E-02 | 3.38549E-03 | 0 |
| 6 | 11.42 | -4.01998E-03 | -3.94345E-02 | 9.48913E-02 | -3.52751E-02 | 0 |
| 7 | -2.53652 | -8.44568E-02 | 4.89645E-02 | -1.66288E-02 | 3.04939E-02 | -1.02838E-02 |
| 8 | 30 | -2.70325E-01 | 1.36067E-01 | -1.60495E-02 | -1.0076E-02 | 2.93549E-03 |
| 9 | -9.13345 | -1.16656E-01 | 4.27449E-02 | -1.18055E-02 | 1.69996E-03 | -1.13271E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4 | mm | 0.051 | printed | TABLE-US-00034 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.52 | mm | 0.006 | printed | TABLE-US-00034 or the text next to it |
| ih | image height of the chief ray, magnitude | 29.8 deg | 2.24 | mm | 0.0448 | printed | TABLE-US-00034 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
