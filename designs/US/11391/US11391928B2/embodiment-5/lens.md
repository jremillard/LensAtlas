# Telephoto lens, 6 elements, 28 mm, f/3.2

- lens: US11391928B2/embodiment-5
- source: US11391928B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: telephoto lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28
- f_number: 3.2
- half_field_deg: 10.8
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Optical image lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 28 mm at f/3.2, with a half field of 10.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.811 | 2.314 | 1.544 / 56 | element 1, asphere |
| 2 | -24.795 | 0.12 | air | asphere |
| 3 | 1731.454 | 1.17 | 1.679 / 18.4 | element 2, asphere |
| 4 | -231.813 | 0.08 | air | asphere |
| 5 | -26.05 | 0.55 | 1.566 / 37.4 | element 3, asphere |
| 6 | 8.332 | 0.978 | air | asphere |
| 7 | -16.159 | 0.38 | 1.544 / 56 | element 4, asphere |
| 8 | -19.983 | 0.21 | air | asphere |
| 9 | -6.171 | 0.851 | 1.686 / 18.4 | element 5, asphere |
| 10 | -7.489 | -0.13 | air | asphere |
| 11 | infinity | 0.22 | air | stop |
| 12 | 3.034 | 0.786 | 1.544 / 56 | element 6, asphere |
| 13 | 3.529 | 12 | air | asphere |
| 14 | infinity | 0.452 | 1.517 / 64.2 |  |
| 15 | infinity | 8.019 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.23147 | 2.1259E-04 | -4.3715E-05 | 3.5521E-06 | -1.6259E-07 | 3.8467E-09 | -2.8763E-11 | 0 |
| 2 | 6.7255 | -6.3046E-05 | 2.0961E-04 | -2.0167E-05 | 1.0924E-06 | -2.7358E-08 | 1.9506E-10 | 0 |
| 3 | 50 | -3.4086E-03 | 7.1214E-04 | -7.553E-05 | 4.5908E-06 | -1.43E-07 | 1.7141E-09 | 0 |
| 4 | -90 | -4.5157E-03 | 1.4865E-03 | -2.0392E-04 | 1.556E-05 | -5.8842E-07 | 8.3962E-09 | 0 |
| 5 | 30.101 | 2.635E-04 | 7.2489E-04 | -1.0642E-04 | 8.1309E-06 | -2.3765E-07 | -1.4457E-09 | 1.2117E-10 |
| 6 | 0.89953 | -9.0285E-04 | -3.5519E-06 | 1.4668E-06 | -3.1327E-08 | -1.1008E-08 | 3.8209E-10 | 0 |
| 7 | -7.4086 | 1.136E-03 | -4.7235E-05 | -5.5495E-07 | 3.0736E-07 | 2.2358E-08 | -1.0182E-09 | 0 |
| 8 | 18.177 | 5.9086E-04 | 1.5489E-04 | -2.1967E-05 | 3.7425E-06 | -3.5264E-07 | 2.153E-08 | -5.675E-10 |
| 9 | -25.023 | 1.0718E-03 | 4.6957E-04 | -8.4713E-05 | 8.6154E-06 | -4.5942E-07 | 1.406E-08 | -2.3538E-10 |
| 10 | -26.861 | 8.9789E-04 | 1.952E-04 | -1.3202E-05 | -2.2639E-06 | 5.0799E-07 | -3.2744E-08 | 7.6556E-10 |
| 12 | -4.5765 | 4.2825E-03 | -1.2708E-03 | 1.7548E-04 | -1.8575E-05 | 1.254E-06 | -4.6314E-08 | 7.1115E-10 |
| 13 | -6.813 | 6.5768E-03 | -1.7848E-03 | 2.6443E-04 | -2.8937E-05 | 2.0319E-06 | -7.9532E-08 | 1.3113E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28 | mm | 0.112 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 11.21 | mm | 0.0897 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 301.08 | mm | 2.41 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -11.09 | mm | 0.0887 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -160.95 | mm | 1.29 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -69.4 | mm | 0.555 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 25.52 | mm | 0.204 | printed | TABLE-US-00012 or the text next to it |
| ih | image height of the chief ray, magnitude | 10.8 deg | 5.4 | mm | 0.108 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
