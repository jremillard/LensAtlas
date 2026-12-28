# Miniature camera lens, 6 elements, 6.83 mm, f/2.4

- lens: US11372204B2/embodiment-2
- source: US11372204B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.83
- f_number: 2.4
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 6.83 mm at f/2.4, with a half field of 20 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.615 | air |  |
| 2 | 1.973 | 1.285 | 1.544 / 55.9 | element 1, asphere |
| 3 | -6.83 | 0.04 | air | asphere |
| 4 | -25.51 | 0.2 | 1.669 / 19.4 | element 2, asphere |
| 5 | 5.696 | 0.131 | air | asphere |
| 6 | infinity | 0.689 | air | stop |
| 7 | 4.438 | 0.23 | 1.669 / 19.4 | element 3, asphere |
| 8 | 2.389 | 0.493 | air | asphere |
| 9 | -14.571 | 0.417 | 1.669 / 19.4 | element 4, asphere |
| 10 | -5.386 | 0.04 | air | asphere |
| 11 | -4.242 | 0.24 | 1.544 / 55.9 | element 5, asphere |
| 12 | -109.504 | 1 | air | asphere |
| 13 | -4.725 | 0.66 | 1.54 / 40 | element 6, asphere |
| 14 | -9.32 | 0.2 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.416 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.2714 | -2.5209E-03 | -2.3753E-03 | 2.2495E-03 | -2.2923E-03 | 3.7669E-04 | 0 | 0 |
| 3 | 18.392 | 1.0705E-01 | -1.755E-01 | 1.3658E-01 | -5.0317E-02 | 7.5011E-03 | 0 | 0 |
| 4 | 16.681 | 1.1443E-01 | -1.6204E-01 | 6.3776E-02 | 4.5784E-02 | -4.2749E-02 | 9.2556E-03 | 0 |
| 5 | -60.368 | 7.6355E-02 | -6.5789E-02 | 3.3469E-03 | 5.2292E-02 | -3.9042E-02 | 7.8637E-03 | 0 |
| 7 | -90 | 3.0865E-02 | -9.1291E-02 | 5.0813E-01 | -1.0001E+00 | 1.2304E+00 | -8.9687E-01 | 2.6369E-01 |
| 8 | -2.4337 | -1.3973E-01 | 3.2441E-01 | -3.3373E-01 | 4.7082E-01 | -2.5989E-01 | 0 | 0 |
| 9 | 55.903 | -2.5908E-01 | 2.6792E-01 | -6.11E-01 | 8.1829E-01 | -3.6462E-01 | 0 | 0 |
| 10 | -33.314 | -6.4492E-01 | 1.4051E+00 | -7.7642E-01 | -3.3804E+00 | 7.031E+00 | -5.1781E+00 | 1.355E+00 |
| 11 | 12.89 | -6.654E-01 | 1.9962E+00 | -1.556E+00 | -3.5264E+00 | 8.2127E+00 | -6.1904E+00 | 1.6475E+00 |
| 12 | -90 | -8.3829E-02 | 3.2643E-01 | -5.9905E-01 | 5.5924E-01 | -2.7738E-01 | 6.635E-02 | -5.3591E-03 |
| 13 | -90 | -7.1821E-02 | 4.9705E-02 | -6.2464E-03 | -3.7122E-03 | 1.7604E-03 | -3.0319E-04 | 1.9062E-05 |
| 14 | -68.195 | -1.4915E-02 | -3.0049E-02 | 3.0698E-02 | -1.322E-02 | 3.1679E-03 | -4.0087E-04 | 2.037E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.83 | mm | 0.0273 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.97 | mm | 0.0238 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.94 | mm | 0.0555 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -8.1 | mm | 0.0648 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 12.54 | mm | 0.1 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -8.12 | mm | 0.065 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -18.69 | mm | 0.15 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
