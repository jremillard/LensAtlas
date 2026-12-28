# Zoom lens, 13 elements, 4.645 to 43.623 mm, f/3.19 to 5.8

- lens: US9285573B2/embodiment-1
- source: US9285573B2
- example: Embodiment 1, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.645 to 43.623
- f_number: 3.19 to 5.8
- half_field_deg: 42.59 to 5.01
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Intellectual Property Management Co., Ltd. from the patent "Zoom lens
system, imaging device and camera". It has 13 elements and 7 aspheric surfaces. The focal length is
4.645 to 43.623 mm at f/3.19 to 5.8, with a half field of 42.59 to 5.01 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d21 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.6449 | 3.19247 | 42.5914 | 0.3063 | 16.7125 | 3.1 | 2.9127 | 0.778167 |
| 2 | 14.2408 | 4.33397 | 15.1233 | 7.9591 | 5.2676 | 4.6876 | 6.6947 | 0.762871 |
| 3 | 43.6229 | 5.80463 | 5.015 | 15.881 | 0.3 | 13.9219 | 3.1688 | 0.761685 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.1664 | 0.65 | 1.84666 / 23.8 | element 1 |
| 2 | 16.8726 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 16.8726 | 2.2937 | 1.497 / 81.6 | element 3 |
| 4 | 58.0822 | 0.15 | air |  |
| 5 | 22.5601 | 1.6884 | 1.8042 / 46.5 | element 4 |
| 6 | 113.6017 | d6 | air |  |
| 7 | 479.6458 | 0.3 | 1.8047 / 41 | element 5, asphere |
| 8 | 5.3533 | 3.5551 | air | asphere |
| 9 | -13.0653 | 0.4 | 1.772 / 50 | element 6, asphere |
| 10 | 1020.1253 | 0.15 | air |  |
| 11 | 19.5586 | 1.0781 | 1.94595 / 18 | element 7 |
| 12 | -89.6361 | d12 | air |  |
| 13 | infinity | 0 | air | stop |
| 14 | 5.1774 | 2.2351 | 1.51845 / 70 | element 8, asphere |
| 15 | -22.9079 | 0.7332 | air | asphere |
| 16 | 7.1279 | 2.0974 | 1.744 / 44.7 | element 9 |
| 17 | -6.8358 | 0.01 | 1.56732 / 42.8 | element 10 |
| 18 | -6.8358 | 0.3 | 1.90366 / 31.3 | element 11 |
| 19 | 4.357 | 1.2885 | air |  |
| 20 | 13.8128 | 0.896 | 1.497 / 81.6 | element 12 |
| 21 | 859.8763 | d21 | air |  |
| 22 | 17.5162 | 1.345 | 1.772 / 50 | element 13, asphere |
| 23 | 96.7809 | d23 | air | asphere |
| 24 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 7 | 0 | -3.89079E-04 | 4.98917E-05 | -1.89028E-06 | 3.10699E-08 | -1.99009E-10 | 0 |
| 8 | 0 | -7.18555E-04 | 3.47356E-05 | 2.99389E-06 | -3.29477E-07 | 1.83371E-08 | -4.67338E-10 |
| 9 | 0 | -3.01424E-05 | 1.09721E-05 | -1.8034E-06 | 1.7403E-07 | -6.08132E-09 | 6.70912E-11 |
| 14 | 0 | -1.01933E-04 | 9.17188E-05 | -2.38544E-05 | 5.70399E-06 | -4.54685E-07 | 9.77076E-09 |
| 15 | 0 | 1.03317E-03 | 7.86252E-05 | -2.01278E-06 | 8.02553E-07 | 2.13081E-07 | -2.40496E-08 |
| 22 | 0 | -6.34089E-05 | -1.95567E-06 | -1.07258E-06 | 6.45858E-09 | 0 | 0 |
| 23 | 0 | 1.99061E-05 | -1.83589E-05 | -4.73078E-07 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.6449 | mm | 0.0186 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.77806 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.5914 deg, position 1 | 3.7 | mm | 0.074 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 14.2408 | mm | 0.057 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.76271 | mm | 0.00712 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.1233 deg, position 2 | 3.902 | mm | 0.078 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 43.6229 | mm | 0.174 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.76177 | mm | 0.0218 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.015 deg, position 3 | 3.902 | mm | 0.078 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
