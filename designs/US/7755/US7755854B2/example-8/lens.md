# Miniature camera lens, 4 elements, 4.74 mm, f/2.88

- lens: US7755854B2/example-8
- source: US7755854B2
- example: Example 8, TABLE-US-00022 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.74
- f_number: 2.88
- half_field_deg: 31.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup apparatus and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length
is 4.74 mm at f/2.88, with a half field of 31.1 degrees.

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
- Half field: 31.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air | stop |
| 2 | 3.655 | 1.02 | 1.5318 / 56 | element 1, asphere |
| 3 | -2.318 | 0.1 | air | asphere |
| 4 | 7.13 | 0.45 | 1.607 / 27 | element 2, asphere |
| 5 | 1.745 | 0.65 | air | asphere |
| 6 | -5.225 | 1.5 | 1.5318 / 56 | element 3, asphere |
| 7 | -1.144 | 0.24 | air | asphere |
| 8 | -8.592 | 0.69 | 1.5318 / 56 | element 4, asphere |
| 9 | 1.455 | 0.6 | air | asphere |
| 10 | infinity | 0.1 | 1.51633 / 64.1 |  |
| 11 | infinity | 0.806147 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -2.7809 | -2.7005E-02 | -1.2129E-02 | -1.6004E-02 | 0 | 0 |
| 3 | 1.6351 | 1.5981E-03 | -3.4671E-03 | -4.0671E-04 | 0 | 0 |
| 4 | -30 | -6.2749E-02 | 2.9073E-02 | -1.4882E-03 | 0 | 0 |
| 5 | -1.9588 | -4.4038E-02 | 3.802E-02 | -8.3151E-03 | 1.0437E-03 | 0 |
| 6 | 5.7114 | 1.4714E-02 | 6.8517E-04 | 9.5787E-03 | -1.7064E-03 | 0 |
| 7 | -3.3363 | -4.9688E-02 | 2.1608E-02 | -4.9641E-03 | 1.7453E-03 | -1.6412E-04 |
| 8 | 15.872 | -4.6469E-02 | 1.6093E-02 | -7.5504E-04 | -5.5724E-04 | 9.7186E-05 |
| 9 | -8.2473 | -5.0312E-02 | 1.3549E-02 | -2.5345E-03 | 2.453E-04 | -1.0564E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.74 | mm | 0.019 | printed | TABLE-US-00022 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.81 | mm | 0.006 | printed | TABLE-US-00022 or the text next to it |
| ih | image height of the chief ray, magnitude | 31.1 deg | 2.835 | mm | 0.0567 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
