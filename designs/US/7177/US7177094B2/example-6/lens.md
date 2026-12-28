# Zoom lens, 9 elements, 6.013 to 14.495 mm, f/2.84 to 4.34

- lens: US7177094B2/example-6
- source: US7177094B2
- example: Example 6, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.013 to 14.495
- f_number: 2.84 to 4.34
- half_field_deg: 32.6 to 13.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and electronic imaging system using
the same". It has 9 elements and 3 aspheric surfaces. The focal length is 6.013 to 14.495 mm at
f/2.84 to 4.34, with a half field of 32.6 to 13.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d14 | d16 |
|---|---|---|---|---|---|---|
| 1 | 6.0125 | 2.8398 | 32.6 | 13.97559 | 1.39898 | 6.84047 |
| 2 | 9.32862 | 3.5522 | 21.6 | 7.36589 | 9.08823 | 5.77938 |
| 3 | 14.49489 | 4.3431 | 13.9 | 1.49906 | 6.32194 | 14.39408 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.8001 | 1.2 | 1.7859 / 44.2 | element 1 |
| 2 | 8.2437 | 2.9 | air |  |
| 3 | infinity | 12.5 | 1.7859 / 44.2 |  |
| 4 | infinity | 0.3 | air |  |
| 5 | 46.5308 | 0.9 | 1.58313 / 59.38 | element 2 |
| 6 | 5.1472 | 0.44 | air | asphere |
| 7 | 7.0137 | 1.9 | 1.834 / 37.16 | element 3 |
| 8 | 19.5923 | d8 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | 5.4144 | 2.5 | 1.7432 / 49.34 | element 4, asphere |
| 11 | 11 | 0.7 | 1.84666 / 23.78 | element 5 |
| 12 | 4.9373 | 0.8 | air |  |
| 13 | 16.3823 | 1.5 | 1.72916 / 54.68 | element 6 |
| 14 | -27.0398 | d14 | air |  |
| 15 | 9.6711 | 1.4 | 1.48749 / 70.23 | element 7 |
| 16 | 12.8264 | d16 | air |  |
| 17 | 40.2313 | 2.1 | 1.7432 / 49.34 | element 8, asphere |
| 18 | -11 | 0.8 | 1.84666 / 23.78 | element 9 |
| 19 | -29.7083 | 0.66 | air |  |
| 20 | infinity | 1.44 | 1.54771 / 62.84 |  |
| 21 | infinity | 0.8 | air |  |
| 22 | infinity | 0.6 | 1.51633 / 64.14 |  |
| 23 | infinity | 1.3602 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -6.1045E-04 | -2.1149E-05 | 6.3248E-07 | -6.3667E-08 |
| 10 | 0 | -2.8497E-04 | -3.916E-06 | -4.1489E-07 | 0 |
| 17 | 0 | -1.5883E-04 | -2.4464E-06 | 4.8112E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.0125 | mm | 0.0241 | printed | TABLE-US-00011 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.6 deg, position 1 | 3.65 | mm | 0.073 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 9.32862 | mm | 0.0373 | printed | TABLE-US-00011 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.6 deg, position 2 | 3.65 | mm | 0.073 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 14.49489 | mm | 0.058 | printed | TABLE-US-00011 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 13.9 deg, position 3 | 3.65 | mm | 0.073 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, aspheric terms.
- The exponent of surface 6 A10 is missing in the patent text; -6.3667 x 10^-8 is used, which
  reproduces the image diagonal of 7.30.
