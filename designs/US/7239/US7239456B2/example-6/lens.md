# Wide-angle lens, 18 elements, 9.6 mm, f/2.89

- lens: US7239456B2/example-6
- source: US7239456B2
- example: Example 6, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 18
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.6
- f_number: 2.89
- half_field_deg: 57.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Nikon Corporation from the patent "Super wide-angle lens system and
image-capturing device using the same". It has 18 elements and 3 aspheric surfaces. The focal length
is 9.6 mm at f/2.89, with a half field of 57.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 57.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.4243 | 3 | 1.834807 | element 1 |
| 2 | 36 | 8.5125 | air |  |
| 3 | 88.9172 | 5.9757 | 1.60342 | element 2 |
| 4 | -1035.1271 | 0.2 | air |  |
| 5 | 55.6701 | 2 | 1.834807 | element 3 |
| 6 | 24.4921 | 0.03 | 1.55389 | element 4 |
| 7 | 16 | 3 | air | asphere |
| 8 | 31.6577 | 1.8 | 1.804 | element 5 |
| 9 | 13.9993 | 4.6833 | air |  |
| 10 | 27.9422 | 0.03 | 1.55389 | element 6, asphere |
| 11 | 30.0568 | 1.8 | 1.804 | element 7 |
| 12 | 21.3769 | 2.0484 | air |  |
| 13 | 83.3011 | 7.9 | 1.834807 | element 8 |
| 14 | 13.6672 | 7.2189 | 1.581439 | element 9 |
| 15 | -23.8796 | 1 | air |  |
| 16 | -51.531 | 7.5482 | 1.834807 | element 10 |
| 17 | 11.7021 | 2.8501 | 1.688931 | element 11 |
| 18 | -511.4076 | 2.5 | air |  |
| 19 | infinity | 2.5 | air | stop |
| 20 | 49.3837 | 3.8308 | 1.698947 | element 12 |
| 21 | -11.5535 | 5.4132 | 1.834807 | element 13 |
| 22 | 45.169 | 1 | air |  |
| 23 | 21.9416 | 4.3577 | 1.583126 | element 14, asphere |
| 24 | -23.4144 | 3.66092 | air |  |
| 25 | 931.0004 | 1.2 | 1.800999 | element 15 |
| 26 | 16.5951 | 6.8029 | 1.49782 | element 16 |
| 27 | -20.8577 | 1 | air |  |
| 28 | 129.9447 | 5.6592 | 1.49782 | element 17 |
| 29 | -16.0099 | 1.2 | 1.800999 | element 18 |
| 30 | -35.6169 | 39.499895 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|---|---|
| 7 | -0.4001 | -2.7406E-04 | -6.3204E-05 | -7.7218E-07 | 2.6957E-07 | -1.08E-09 | 2.3419E-12 | -4.9029E-16 |
| 10 | -98 | 1.2351E-03 | -1.7517E-05 | -4.85E-06 | 1.046E-07 | 7.1238E-10 | 1.2855E-11 | -2.5861E-14 |
| 23 | -0.5238 | -6.2611E-05 | -6.7244E-06 | -4.1881E-07 | -9.8355E-08 | 1.5649E-09 | -1.2689E-11 | 3.6962E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.6 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
