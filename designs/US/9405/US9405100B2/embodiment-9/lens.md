# Miniature camera lens, 6 elements, 3.75 mm, f/2.25

- lens: US9405100B2/embodiment-9
- source: US9405100B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.75
- f_number: 2.25
- half_field_deg: 37.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.75 mm at f/2.25, with a
half field of 37.3 degrees.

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
- Half field: 37.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.253 | air | stop |
| 2 | 1.472 | 0.467 | 1.544 / 55.9 | element 1, asphere |
| 3 | 13.066 | 0.198 | air | asphere |
| 4 | -5.659 | 0.25 | 1.65 / 21.4 | element 2, asphere |
| 5 | 9.448 | 0.209 | air | asphere |
| 6 | 5.478 | 0.478 | 1.544 / 55.9 | element 3, asphere |
| 7 | 53.006 | 0.364 | air | asphere |
| 8 | -2.418 | 0.453 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.083 | 0.07 | air | asphere |
| 10 | -3.228 | 0.394 | 1.583 / 30.2 | element 5, asphere |
| 11 | -3.641 | 0.247 | air | asphere |
| 12 | -4.543 | 0.579 | 1.53 / 55.8 | element 6, asphere |
| 13 | 1.829 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.305 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.11941 | 6.6018E-03 | 4.2878E-02 | 5.171E-02 | -4.7087E-01 | 9.3977E-01 | -6.4751E-01 | 0 |
| 3 | 2.6303 | 3.8742E-03 | 5.6943E-02 | -3.0745E-01 | 6.9641E-01 | -8.8727E-01 | 2.6447E-01 | 0 |
| 4 | -1 | 6.5278E-03 | 2.761E-01 | -1.004E+00 | 2.1186E+00 | -2.6876E+00 | 1.2659E+00 | 0 |
| 5 | -14.392 | -4.8042E-02 | 4.5649E-01 | -1.0431E+00 | 1.7683E+00 | -1.7285E+00 | 7.3759E-01 | 0 |
| 6 | -7.3165 | -2.3979E-01 | 2.5499E-01 | -4.7326E-01 | 6.5137E-01 | -4.7999E-01 | 1.5835E-01 | 0 |
| 7 | -20 | -1.3984E-01 | -2.3033E-02 | 3.4853E-02 | -1.8006E-03 | -1.6335E-03 | 0 | 0 |
| 8 | -0.56564 | -5.3796E-02 | -1.0996E-01 | -8.8751E-03 | 2.5706E-01 | -1.8086E-01 | 3.5756E-02 | 0 |
| 9 | -1.0158 | 9.5124E-02 | -1.9462E-01 | 1.2004E-01 | 2.3369E-02 | -1.9355E-02 | 1.0974E-03 | 0 |
| 10 | -24.737 | -3.6509E-02 | -6.7899E-03 | 1.057E-03 | -1.8894E-03 | 2.5699E-05 | 0 | 0 |
| 11 | -15.837 | -2.299E-02 | 8.0124E-04 | -5.6126E-04 | 3.4463E-04 | -1.914E-04 | 0 | 0 |
| 12 | -50 | -1.4338E-01 | -1.0711E-02 | 9.8961E-02 | -7.7641E-02 | 2.7727E-02 | -4.7428E-03 | 3.1657E-04 |
| 13 | -3.4499 | -1.515E-01 | 7.9095E-02 | -2.9464E-02 | 7.2539E-03 | -1.2081E-03 | 1.2009E-04 | -5.121E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.75 | mm | 0.015 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.41 | mm | 0.0433 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.19 | mm | 0.0895 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.22 | mm | 0.0258 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -75.24 | mm | 0.602 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.39 | mm | 0.0191 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
