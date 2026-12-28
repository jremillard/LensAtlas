# Miniature camera lens, 5 elements, 3.979 mm, f/2.31

- lens: US8988793B2/example-6
- source: US8988793B2
- example: Example 6, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.979
- f_number: 2.31
- half_field_deg: 33.16
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 3.979 mm at f/2.31, with a half field of 33.16 degrees.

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
- Half field: 33.16 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.59 | 0.6 | 1.5346 / 56 | element 1, stop, asphere |
| 2 | -16.56 | 0.06 | air | asphere |
| 3 | 8.436 | 0.32 | 1.6142 / 26 | element 2, asphere |
| 4 | 1.883 | 0.335 | air | asphere |
| 5 | 10.292 | 0.473 | 1.5346 / 56 | element 3, asphere |
| 6 | -167.773 | 0.415 | air | asphere |
| 7 | -15.454 | 0.4 | 1.6142 / 26 | element 4, asphere |
| 8 | -17.008 | 0.141 | air | asphere |
| 9 | 1.471 | 0.682 | 1.5346 / 56 | element 5, asphere |
| 10 | 1.217 | 0.235 | air | asphere |
| 11 | infinity | 0.3 | 1.5163 / 64.12 |  |
| 12 | infinity | 0.753 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -8.004E-04 | -8.196E-06 | 2.416E-02 | -2.586E-02 | 0 | 0 | 0 |
| 2 | 0 | -3.486E-02 | 2.044E-01 | -2.8E-01 | 9.556E-02 | 0 | 0 | 0 |
| 3 | 0 | -1.388E-01 | 3.993E-01 | -5.544E-01 | 2.433E-01 | 0 | 0 | 0 |
| 4 | 0 | -1.172E-01 | 3.061E-01 | -3.445E-01 | 1.675E-01 | 0 | 0 | 0 |
| 5 | 0 | -1.459E-01 | 1.994E-01 | -1.359E-01 | 5.642E-02 | 0 | 0 | 0 |
| 6 | 0 | -1.874E-01 | 2.176E-01 | -2.585E-01 | 1.688E-01 | -1.241E-02 | -3.692E-02 | 1.556E-02 |
| 7 | 0 | 1.025E-01 | -1.608E-01 | 8.611E-02 | -2.751E-02 | -4.373E-03 | 1.437E-03 | 2.803E-05 |
| 8 | 0 | -6.126E-02 | 1.017E-01 | -7.784E-02 | 2.308E-02 | -3.258E-03 | 1.012E-04 | 5.961E-05 |
| 9 | -3.38 | -3.407E-01 | 1.849E-01 | -4.941E-02 | -1.273E-04 | 1.372E-03 | 3.205E-04 | -8.787E-05 |
| 10 | -3.76 | -1.538E-01 | 6.762E-02 | -2.105E-02 | 3.332E-03 | -2.907E-04 | 2.443E-05 | -2.729E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.979 | mm | 0.0159 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
