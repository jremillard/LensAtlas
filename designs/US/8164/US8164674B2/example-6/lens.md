# Zoom lens, 9 elements, 5.042 to 48.604 mm, f/2.83 to 6

- lens: US8164674B2/example-6
- source: US8164674B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.042 to 48.604
- f_number: 2.83 to 6
- half_field_deg: 40.35 to 4.49
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus equipped with same". It has 9 elements and 8 aspheric surfaces. The focal
length is 5.042 to 48.604 mm at f/2.83 to 6, with a half field of 40.35 to 4.49 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d14 | d16 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.04213 | 2.82526 | 40.35 | 0.3 | 13.48096 | 2.06125 | 3.36402 | 0.38647 |
| 2 | 15.62558 | 4.97425 | 13.58 | 7.27085 | 6.43344 | 12.78177 | 1.02045 | 0.41639 |
| 3 | 48.60408 | 6 | 4.49 | 18.21919 | 0.21034 | 17.21727 | 1.92846 | 0.43319 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.5092 | 3.8407 | 1.788 / 47.37 | element 1 |
| 2 | -31.378 | 0.0996 | 1.63387 / 23.38 | element 2 |
| 3 | -178.3296 | d3 | air | asphere |
| 4 | 325.4751 | 0.8 | 1.85135 / 40.1 | element 3, asphere |
| 5 | 6.5718 | 2.9145 | air | asphere |
| 6 | -94.5898 | 1.4574 | 1.94595 / 17.98 | element 4 |
| 7 | -15.2329 | 0.7 | 1.7432 / 49.34 | element 5 |
| 8 | 118.2346 | d8 | air | asphere |
| 9 | infinity | 0 | air | stop |
| 10 | 4.7528 | 2.3618 | 1.59201 / 67.02 | element 6, asphere |
| 11 | -21.9098 | 0.101 | air | asphere |
| 12 | 6.4631 | 1.6574 | 1.497 / 81.54 | element 7 |
| 13 | -6.7779 | 0.5689 | 1.62004 / 36.26 | element 8 |
| 14 | 3.2368 | d14 | air |  |
| 15 | 20.7709 | 3.1434 | 1.52542 / 55.78 | element 9, asphere |
| 16 | -13.8253 | d16 | air | asphere |
| 17 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 8.3809E-06 | 1.1954E-08 | 7.4863E-11 | -2.0898E-12 | 0 |
| 4 | 0 | -2.8582E-04 | 1.596E-05 | -5.1652E-07 | 7.2923E-09 | -4.1716E-11 |
| 5 | 0 | -2.6296E-05 | 3.2055E-06 | 1.0291E-06 | -1.2688E-08 | -1.2986E-09 |
| 8 | 0 | -4.0466E-04 | 3.951E-06 | -8.1664E-07 | 2.8866E-08 | -5.7841E-11 |
| 10 | 0 | -2.7296E-04 | 1.5915E-05 | -7.9974E-08 | 4.8361E-07 | 2.081E-08 |
| 11 | 0 | 1.21E-03 | 4.9644E-05 | -2.6834E-06 | 1.7408E-06 | -5.0032E-10 |
| 15 | -1.2413 | 2.4587E-04 | 6.1111E-06 | -1.0328E-06 | 0 | 0 |
| 16 | -20.6197 | -2.7845E-04 | -2.6018E-07 | -7.4384E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.04213 | mm | 0.0202 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.84402 | mm | 0.0194 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.35 deg, position 1 | 3.83 | mm | 0.0766 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 15.62558 | mm | 0.0625 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 2.53037 | mm | 0.0101 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 13.58 deg, position 2 | 3.83 | mm | 0.0766 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 48.60408 | mm | 0.194 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.45519 | mm | 0.0243 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.49 deg, position 3 | 3.83 | mm | 0.0766 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
