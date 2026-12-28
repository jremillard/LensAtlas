# Wide-angle lens, 18 elements, 24.257 mm, f/2.55

- lens: US12754396B2/example-7
- source: US12754396B2
- example: Example 7, TABLE-US-00025 in text.md
- type: wide-angle lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.257
- f_number: 2.55
- half_field_deg: 49.45
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Imaging
optical system, image capture device, and camera system". It has 18 elements and 8 aspheric
surfaces. The focal length is 24.257 mm at f/2.55, with a half field of 49.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 49.4514 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.5125 | 1.5 | 1.8061 / 40.7 | element 1 |
| 2 | 16.2524 | 3.8356 | air |  |
| 3 | 24.4902 | 1.5 | 1.55332 / 71.7 | element 2, asphere |
| 4 | 16.3786 | 9.7096 | air | asphere |
| 5 | -69.2156 | 1.7607 | 1.437 / 95.1 | element 3 |
| 6 | 27.3539 | 0.01 | 1.56732 / 42.8 | element 4 |
| 7 | 27.3539 | 6.7489 | 1.85451 / 25.2 | element 5 |
| 8 | -381.0535 | 1.6553 | air |  |
| 9 | -39.6201 | 2.9529 | 1.92119 / 24 | element 6 |
| 10 | 47.9795 | 0.3 | air |  |
| 11 | 26.4095 | 10 | 1.81055 / 41.1 | element 7, asphere |
| 12 | -84.4315 | 2.5553 | air | asphere |
| 13 | 37.4349 | 1.2 | 1.6896 / 31.1 | element 8 |
| 14 | 18.4764 | 0.01 | 1.56732 / 42.8 | element 9 |
| 15 | 18.4764 | 6.6839 | 1.55032 / 75.5 | element 10 |
| 16 | -25.7563 | 0.3 | air |  |
| 17 | infinity | 1.2395 | air | stop |
| 18 | 120.3554 | 2.8421 | 1.98612 / 16.5 | element 11 |
| 19 | -77.413 | 0.6014 | air |  |
| 20 | -48.6424 | 1.1 | 1.68948 / 31 | element 12, asphere |
| 21 | 29.3668 | 8.6771 | air | asphere |
| 22 | -133.8294 | 3.5039 | 1.6935 / 53.2 | element 13, asphere |
| 23 | -33.1144 | 0.3 | air | asphere |
| 24 | 308.2462 | 6.9443 | 1.8042 / 46.5 | element 14 |
| 25 | -27.9059 | 0.3 | air |  |
| 26 | -53.1993 | 1.4445 | 1.77047 / 29.7 | element 15 |
| 27 | 58.8314 | 1.7982 | air |  |
| 28 | 236.4087 | 1.5 | 1.85883 / 30 | element 16 |
| 29 | 34.1984 | 0.01 | 1.56732 / 42.8 | element 17 |
| 30 | 34.1984 | 10 | 1.497 / 81.6 | element 18 |
| 31 | -943.3438 | 15.8 | air |  |
| 32 | infinity | 1.8 | 1.5168 / 64.2 |  |
| 33 | infinity | 1.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 5.67399E-05 | -2.47601E-07 | 8.85683E-10 | -1.39713E-12 | 0 |
| 4 | 0 | 4.85467E-05 | -2.63094E-07 | -2.02109E-11 | 3.89121E-12 | -2.08238E-14 |
| 11 | 0 | 9.36748E-06 | 5.17976E-08 | 1.08073E-10 | 1.99184E-13 | -7.63348E-16 |
| 12 | 0 | 3.68431E-05 | 1.86544E-08 | 2.0013E-09 | -1.46863E-11 | 5.98419E-14 |
| 20 | 0 | 3.90862E-06 | -4.65962E-08 | 6.186E-10 | -3.14226E-12 | 0 |
| 21 | 0 | 4.54168E-06 | -3.83384E-08 | 3.95795E-10 | -1.94339E-12 | 0 |
| 22 | 0 | 2.95662E-06 | 8.18846E-08 | -5.1227E-11 | -5.58432E-13 | -1.18581E-15 |
| 23 | 0 | 2.25409E-05 | 6.39758E-08 | 2.29688E-10 | -1.40623E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.2568 | mm | 0.097 | printed | TABLE-US-00025 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 19.1 | mm | 0.0764 | printed | TABLE-US-00025 or the text next to it |
| ih | image height of the chief ray, magnitude | 49.4514 deg | 27.5 | mm | 0.55 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
