# Wide-angle lens, 5 elements, 0.7 mm, f/2.02

- lens: US10107993B2/example-9
- source: US10107993B2
- example: Example 9, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.7
- f_number: 2.02
- half_field_deg: 110
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Wide-angle optical system and image pickup
apparatus using the same". It has 5 elements and 8 aspheric surfaces. The focal length is 0.7 mm at
f/2.02, with a half field of 110 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 110 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.416 | 0.9 | 1.883 / 40.76 | element 1 |
| 2 | 3.961 | 3.4 | air |  |
| 3 | 42.888 | 1.71 | 1.52559 / 56.45 | element 2, asphere |
| 4 | 1.534 | 1.65 | air | asphere |
| 5 | 7.258 | 2.3 | 1.61421 / 25.6 | element 3, asphere |
| 6 | -4.038 | 2.22 | air | asphere |
| 7 | infinity | 0.32 | air | stop |
| 8 | 2.919 | 1.8 | 1.52559 / 56.45 | element 4, asphere |
| 9 | -1.167 | 0.2 | air | asphere |
| 10 | -2.863 | 0.7 | 1.61421 / 25.6 | element 5, asphere |
| 11 | -50 | 0.3 | air | asphere |
| 12 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.3 | air |  |
| 14 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.30092E-02 | -2.02235E-03 | 1.14642E-04 | -2.4055E-06 |
| 4 | -0.762 | 4.83299E-03 | -8.9054E-03 | 1.10715E-03 | -5.98191E-05 |
| 5 | 0 | 1.5435E-03 | 9.26327E-04 | -1.81763E-04 | 6.66033E-06 |
| 6 | 0 | 1.1541E-02 | -1.02216E-03 | 4.7221E-05 | -8.82448E-07 |
| 8 | 0 | -2.78987E-02 | 1.66257E-03 | 6.44183E-03 | 3.43928E-03 |
| 9 | -0.835 | 1.04148E-01 | -2.37305E-02 | -2.81227E-02 | 1.72198E-02 |
| 10 | 0 | 5.29809E-02 | -4.94964E-02 | -2.17119E-02 | 1.47986E-02 |
| 11 | 0 | 4.85141E-02 | -5.19321E-02 | 1.2507E-02 | -1.024E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.7 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Image height 1.814 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
