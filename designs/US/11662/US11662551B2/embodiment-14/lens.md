# Miniature camera lens, 4 elements, 3.67 mm, f/1.38

- lens: US11662551B2/embodiment-14
- source: US11662551B2
- example: Embodiment 14, TABLE-US-00039 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.67
- f_number: 1.38
- half_field_deg: 35.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens assembly, image
capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length
is 3.67 mm at f/1.38, with a half field of 35.6 degrees.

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
- Half field: 35.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.843 | 0.971 | 1.66 / 20.4 | element 1, asphere |
| 2 | 4.628 | 0.22 | air | asphere |
| 3 | infinity | 0.453 | air | stop |
| 4 | -5.279 | 0.26 | 1.66 / 20.4 | element 2, asphere |
| 5 | 33.444 | -0.142 | air | asphere |
| 6 | infinity | 0.285 | air |  |
| 7 | 124.931 | 0.735 | 1.66 / 20.4 | element 3, asphere |
| 8 | -3.499 | 0.547 | air | asphere |
| 9 | 1.696 | 0.56 | 1.614 / 26 | element 4, asphere |
| 10 | 1.249 | 0.5 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.2 |  |
| 12 | infinity | 0.369 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.6993E-02 | 7.1556E-02 | -1.3981E-01 | 1.595E-01 | -1.0183E-01 | 3.4098E-02 | -4.6358E-03 |
| 2 | -98.985 | 1.2279E-01 | -1.9279E-01 | 3.0551E-01 | -3.6446E-01 | 2.8046E-01 | -1.2091E-01 | 2.1526E-02 |
| 4 | 0 | -1.278E-01 | -4.4407E-03 | 5.0629E-01 | -1.8511E+00 | 3.0883E+00 | -2.7241E+00 | 1.2335E+00 |
| 5 | 0 | -2.2156E-01 | 5.0114E-01 | -1.2204E+00 | 1.8988E+00 | -1.9996E+00 | 1.3858E+00 | -5.5537E-01 |
| 7 | 90 | -1.4712E-01 | 2.3579E-01 | -6.9822E-01 | 1.7431E+00 | -3.261E+00 | 3.8101E+00 | -2.5919E+00 |
| 8 | -55.499 | -3.4011E-01 | 5.7713E-01 | -9.9035E-01 | 1.2989E+00 | -1.1742E+00 | 6.8732E-01 | -2.4379E-01 |
| 9 | -1 | -3.6379E-01 | 1.9036E-01 | -9.1889E-02 | 4.04E-02 | -1.2562E-02 | 2.5008E-03 | -3.041E-04 |
| 10 | -1 | -3.2123E-01 | 1.8009E-01 | -8.4807E-02 | 2.9238E-02 | -7.1024E-03 | 1.1829E-03 | -1.2878E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 4 | -2.2514E-01 | 0 |
| 5 | 9.609E-02 | 0 |
| 7 | 9.4793E-01 | -1.4531E-01 |
| 8 | 4.7331E-02 | -3.8599E-03 |
| 9 | 2.0665E-05 | -6.0384E-07 |
| 10 | 8.2821E-06 | -2.3877E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.67 | mm | 0.0147 | printed | TABLE-US-00039 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.08 | mm | 0.0326 | printed | TABLE-US-00039 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.89 | mm | 0.0551 | printed | TABLE-US-00039 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.17 | mm | 0.0414 | printed | TABLE-US-00039 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -14.76 | mm | 0.118 | printed | TABLE-US-00039 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  conic constants.
