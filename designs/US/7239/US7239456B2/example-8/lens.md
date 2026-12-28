# Wide-angle lens, 19 elements, 9.567 mm, f/2.9

- lens: US7239456B2/example-8
- source: US7239456B2
- example: Example 8, TABLE-US-00008 in text.md
- type: wide-angle lens
- elements: 19
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.567
- f_number: 2.9
- half_field_deg: 57.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Nikon Corporation from the patent "Super wide-angle lens system and
image-capturing device using the same". It has 19 elements and 3 aspheric surfaces. The focal length
is 9.567 mm at f/2.9, with a half field of 57.4 degrees.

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
- Half field: 57.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.2661 | 3 | 1.834807 | element 1 |
| 2 | 36 | 8.8 | air |  |
| 3 | 83.8526 | 6.1778 | 1.60342 | element 2 |
| 4 | -1743.6769 | 0.2 | air |  |
| 5 | 62.2757 | 2 | 1.834807 | element 3 |
| 6 | 24.7178 | 0.03 | 1.55389 | element 4 |
| 7 | 16 | 3 | air | asphere |
| 8 | 32.008 | 1.8 | 1.804 | element 5 |
| 9 | 14.4893 | 4.5658 | air |  |
| 10 | 28.5432 | 0.03 | 1.55389 | element 6, asphere |
| 11 | 30.0496 | 1.8 | 1.804 | element 7 |
| 12 | 19.912 | 2.3084 | air |  |
| 13 | 85.2909 | 7.9 | 1.834807 | element 8 |
| 14 | 14.3748 | 7.771 | 1.581439 | element 9 |
| 15 | -29.9543 | 1 | air |  |
| 16 | -124.002 | 7.9 | 1.834807 | element 10 |
| 17 | 10.4109 | 2.9009 | 1.688931 | element 11 |
| 18 | 107.6002 | 2.5 | air |  |
| 19 | infinity | 2.5 | air | stop |
| 20 | 25.4917 | 4.2387 | 1.698947 | element 12 |
| 21 | -13.1233 | 2.9254 | 1.834807 | element 13 |
| 22 | 30.346 | 1 | air |  |
| 23 | 18.6462 | 0.1 | 1.55389 | element 14, asphere |
| 24 | 18.7816 | 3.9274 | 1.58313 | element 15 |
| 25 | -34.166 | 2.59195 | air |  |
| 26 | -146.3255 | 1.2 | 1.800999 | element 16 |
| 27 | 21.8526 | 5.9159 | 1.49782 | element 17 |
| 28 | -17.9639 | 0.2 | air |  |
| 29 | 94.0076 | 7.1721 | 1.49782 | element 18 |
| 30 | -11.2149 | 1.2 | 1.800999 | element 19 |
| 31 | -26.0232 | 39.462001 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|---|---|
| 7 | -0.4154 | -3.3743E-04 | -5.5904E-05 | -9.1178E-07 | 2.5516E-07 | -1.0582E-09 | 2.5841E-12 | -1.1711E-15 |
| 10 | -98 | 1.0204E-03 | 1.8608E-05 | -6.8053E-06 | 1.0391E-07 | 1.5151E-09 | 7.5178E-12 | -1.8108E-14 |
| 23 | -0.1389 | -6.243E-05 | -4.5806E-06 | -8.1856E-07 | -6.5984E-08 | 1.9593E-09 | -2.1539E-11 | 7.6069E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.567 | mm | 0.0383 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
