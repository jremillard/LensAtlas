# Miniature camera lens, 6 elements, 4.04 mm, f/2.2

- lens: US9366841B2/example-4
- source: US9366841B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.04
- f_number: 2.2
- half_field_deg: 34.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 4.04 mm at f/2.2, with a half field of 34.3 degrees.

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
- Half field: 34.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.199 | 0.779 | 1.535 / 56.1 | element 1, asphere |
| 2 | -6.189 | -0.025 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | 2.689 | 0.32 | 1.6355 / 24 | element 2, asphere |
| 5 | 1.262 | 0.299 | air | asphere |
| 6 | 5.128 | 0.511 | 1.535 / 56.1 | element 3, asphere |
| 7 | -8.502 | 0.335 | air | asphere |
| 8 | -1.242 | 0.32 | 1.6142 / 26 | element 4, asphere |
| 9 | -2.587 | 0.025 | air | asphere |
| 10 | 3.89 | 0.525 | 1.535 / 56.1 | element 5, asphere |
| 11 | -2.019 | 0.405 | air | asphere |
| 12 | -11.016 | 0.596 | 1.535 / 56.1 | element 6, asphere |
| 13 | 2.423 | 0.3 | air | asphere |
| 14 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.547 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.01124 | -4.401E-04 | 1.42E-02 | -2.08E-02 | 1.444E-02 | -1.066E-03 | -2.248E-03 | 0 |
| 2 | -248.2 | 4.37E-02 | -1.229E-02 | 1.493E-02 | -5.074E-02 | 3.718E-02 | -1.202E-02 | 0 |
| 4 | -8.863 | -9.672E-04 | 1.48E-03 | 5.133E-02 | -1.195E-01 | -9.295E-03 | 1.252E-01 | -7.653E-02 |
| 5 | -5.543 | 4.95E-02 | -7.857E-03 | -2.161E-02 | -5.836E-04 | -2.489E-03 | -8.496E-03 | -1.298E-03 |
| 6 | -9.334 | -2.684E-02 | -3.815E-03 | -5.982E-03 | 1.708E-03 | -1.119E-02 | 4.147E-02 | -3.25E-02 |
| 7 | -29.28 | -4.035E-02 | -3.454E-03 | -6.219E-02 | 4.593E-02 | -2.243E-03 | -1.296E-02 | -6.031E-03 |
| 8 | 0.2439 | 2.058E-01 | -9.988E-02 | 8.197E-02 | 1.409E-01 | -1.809E-01 | 6.322E-02 | 0 |
| 9 | 0.2831 | -1.309E-01 | 8.644E-02 | 7.415E-03 | -2.02E-04 | -7.082E-03 | 0 | 0 |
| 10 | -52.45 | -9.165E-02 | 3.48E-02 | -2.605E-02 | -2.253E-04 | -6.047E-05 | 0 | 0 |
| 11 | -8.364 | 8.44E-02 | -4.622E-02 | -2.391E-04 | 1.717E-03 | 2.658E-07 | 0 | 0 |
| 12 | 3.347 | 9.551E-03 | 8.061E-05 | 1.356E-06 | 3.115E-05 | -6.982E-06 | 1.049E-08 | -1.186E-09 |
| 13 | -13.62 | -2.176E-02 | 3.296E-03 | -6.541E-04 | 6.974E-05 | 1.396E-07 | 2.866E-08 | -7.799E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.04 | mm | 0.0162 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.12 | mm | 0.025 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.06 | mm | 0.0325 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.04 | mm | 0.0483 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.24 | mm | 0.0339 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.56 | mm | 0.0205 | printed | TABLE-US-00004 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.64 | mm | 0.0291 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element2` (calculated -4.09925): printed -4.06, the table's element gives
  -4.099.
- **Doubtful value** `f_element4` (calculated -4.27658): printed -4.24, the table's element gives
  -4.277.
