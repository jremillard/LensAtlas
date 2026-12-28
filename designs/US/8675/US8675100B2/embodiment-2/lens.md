# Zoom lens, 12 elements, 4.647 to 43.654 mm, f/3.21 to 6.13

- lens: US8675100B2/embodiment-2
- source: US8675100B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.647 to 43.654
- f_number: 3.21 to 6.13
- half_field_deg: 42.45 to 5.01
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 12 elements and 10 aspheric surfaces. The focal length is 4.647 to 43.654 mm at f/3.21 to
6.13, with a half field of 42.45 to 5.01 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d17 | d19 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.6471 | 3.20754 | 42.4452 | 0.3 | 16.2859 | 1.5 | 2.3798 | 5.0037 | 0.793247 |
| 2 | 14.2377 | 4.74466 | 15.0755 | 7.4082 | 5.5822 | 8.4137 | 2.4889 | 4.8946 | 0.773327 |
| 3 | 43.6544 | 6.12716 | 5.0085 | 17.3332 | 0.6079 | 12.7778 | 4.8495 | 2.534 | 0.758693 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.1452 | 0.65 | 1.84666 / 23.8 | element 1 |
| 2 | 13.3398 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 13.3398 | 3.2686 | 1.58332 / 59.1 | element 3 |
| 4 | -589.9518 | d4 | air | asphere |
| 5 | 87.4404 | 0.3 | 1.84973 / 40.6 | element 4, asphere |
| 6 | 5.3701 | 2.9977 | air | asphere |
| 7 | -26.6953 | 0.4 | 1.772 / 50 | element 5, asphere |
| 8 | 28.6204 | 0.15 | air |  |
| 9 | 12.9288 | 1.2049 | 1.94595 / 18 | element 6 |
| 10 | 77.4251 | d10 | air |  |
| 11 | infinity | 0.4 | air | stop |
| 12 | 4.7809 | 1.9714 | 1.51776 / 69.9 | element 7, asphere |
| 13 | -21.6748 | 0.3805 | air | asphere |
| 14 | 8.2762 | 1.0491 | 1.6968 / 55.5 | element 8 |
| 15 | -36.8124 | 0.01 | 1.56732 / 42.8 | element 9 |
| 16 | -36.8124 | 0.3 | 1.684 / 31.3 | element 10 |
| 17 | 4.4974 | d17 | air | asphere |
| 18 | 38.6214 | 0.5 | 1.684 / 31.3 | element 11, asphere |
| 19 | 19.5551 | d19 | air |  |
| 20 | 28.6758 | 1.3553 | 1.58332 / 59.1 | element 12, asphere |
| 21 | -20.5708 | d21 | air | asphere |
| 22 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 4 | 0 | 7.09435E-06 | 1.39413E-08 | -3.55887E-10 | 1.7942E-12 | 0 | 0 |
| 5 | 0 | -9.04835E-04 | 6.38967E-05 | -1.99616E-06 | 2.89852E-08 | -1.62345E-10 | 0 |
| 6 | 0 | -1.12009E-03 | 1.90764E-05 | 2.12713E-06 | -6.28475E-08 | -1.45269E-09 | 0 |
| 7 | 0 | 3.91664E-05 | -3.88322E-06 | 4.36023E-07 | -6.37301E-09 | 0 | 0 |
| 12 | 0 | -4.60614E-04 | -1.66676E-05 | -6.31506E-06 | 2.29012E-06 | -2.84467E-07 | 1.58823E-08 |
| 13 | 0 | 2.3783E-04 | -2.99392E-05 | 1.26348E-05 | -1.02151E-06 | 6.60245E-08 | 1.78751E-09 |
| 17 | 0 | 1.55075E-03 | 1.22167E-04 | -6.78885E-06 | 9.45007E-07 | 0 | 0 |
| 18 | 0 | -2.46048E-04 | 1.29409E-05 | 2.04153E-08 | -1.93577E-08 | 0 | 0 |
| 20 | 0 | 1.37841E-03 | -8.9531E-05 | 5.88917E-06 | -2.03229E-07 | 2.85975E-09 | 0 |
| 21 | 0 | 1.41685E-03 | -9.96748E-05 | 6.44922E-06 | -2.09304E-07 | 2.51268E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.6471 | mm | 0.0186 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.79321 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.4452 deg, position 1 | 3.65 | mm | 0.073 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 14.2377 | mm | 0.057 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.77325 | mm | 0.00712 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.0755 deg, position 2 | 3.902 | mm | 0.078 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 43.6544 | mm | 0.175 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.75869 | mm | 0.0218 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.0085 deg, position 3 | 3.902 | mm | 0.078 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
