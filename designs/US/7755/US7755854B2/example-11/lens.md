# Miniature camera lens, 4 elements, 3.99 mm, f/2.88

- lens: US7755854B2/example-11
- source: US7755854B2
- example: Example 11, TABLE-US-00031 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.99
- f_number: 2.88
- half_field_deg: 29.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup apparatus and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length
is 3.99 mm at f/2.88, with a half field of 29.8 degrees.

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
| 2 | 4.437 | 0.91 | 1.5318 / 56 | element 1, asphere |
| 3 | -1.692 | 0.1 | air | asphere |
| 4 | 3.332 | 0.4 | 1.607 / 27 | element 2, asphere |
| 5 | 1.402 | 0.76 | air | asphere |
| 6 | -1.893 | 0.78 | 1.5318 / 56 | element 3, asphere |
| 7 | -0.824 | 0.23 | air | asphere |
| 8 | -9.459 | 0.5 | 1.5318 / 56 | element 4, asphere |
| 9 | 1.002 | 0.4 | air | asphere |
| 10 | infinity | 0.1 | 1.5163 / 64.1 |  |
| 11 | infinity | 0.64 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 3.06963 | -9.09842E-02 | -4.26341E-02 | -2.68432E-02 | 0 | 0 |
| 3 | 0.295776 | -3.40268E-03 | 1.56994E-02 | -2.96831E-02 | 0 | 0 |
| 4 | 1.69798 | -5.15699E-02 | 1.03182E-01 | -3.84753E-02 | 0 | 0 |
| 5 | -1.0431 | -4.20513E-02 | 6.30603E-02 | 4.04641E-02 | -3.51919E-02 | 0 |
| 6 | -6.65112 | -3.67947E-03 | 1.85963E-02 | 1.83005E-02 | -6.7512E-03 | 0 |
| 7 | -3.43373 | -5.05171E-02 | 6.73357E-02 | -1.29721E-02 | 2.40539E-03 | -6.08799E-04 |
| 8 | 28.5728 | -3.92915E-02 | 1.43897E-02 | 4.16282E-03 | -5.21667E-03 | 1.1766E-03 |
| 9 | -9.7156 | -9.80937E-02 | 4.07515E-02 | -1.18892E-02 | 1.57302E-03 | -8.8919E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.99 | mm | 0.016 | printed | TABLE-US-00031 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.64 | mm | 0.006 | printed | TABLE-US-00031 or the text next to it |
| ih | image height of the chief ray, magnitude | 29.8 deg | 2.24 | mm | 0.0448 | printed | TABLE-US-00031 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
