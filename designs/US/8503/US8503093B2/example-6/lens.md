# Zoom lens, 7 elements, 4.2 to 17.8 mm, f/2.93 to 7.39

- lens: US8503093B2/example-6
- source: US8503093B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.2 to 17.8
- f_number: 2.93 to 7.39
- half_field_deg: 39.5 to 10.37
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and method for
manufacturing zoom lens". It has 7 elements and 4 aspheric surfaces. The focal length is 4.2 to 17.8
mm at f/2.93 to 7.39, with a half field of 39.5 to 10.37 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 4.2 | 2.93 | 39.5 | 10.853 | 3.649 | 1.216 |
| 2 | 8.65 | 4.29 | 21.14 | 3.959 | 8.732 | 0.974 |
| 3 | 17.8 | 7.39 | 10.37 | 0.604 | 18.498 | 0.509 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -53.6797 | 0.6 | 1.72916 / 54.61 | element 1 |
| 2 | 4.407 | 1.3 | air |  |
| 3 | 10.1496 | 1.6 | 1.6074 / 27 | element 2, asphere |
| 4 | 401.3754 | d4 | air | asphere |
| 5 | infinity | -0.2 | air | stop |
| 6 | 3.3492 | 1.4 | 1.6935 / 53.18 | element 3, asphere |
| 7 | -25.3374 | 0.35 | air |  |
| 8 | 15.8658 | 0.4 | 1.72825 / 28.38 | element 4 |
| 9 | 2.6358 | 0.5 | air |  |
| 10 | 6.2878 | 1 | 1.7725 / 49.62 | element 5 |
| 11 | 15.4609 | d11 | air |  |
| 12 | 19.2128 | 1.8 | 1.5311 / 55.91 | element 6 |
| 13 | -11.7544 | d13 | air | asphere |
| 14 | -16.9195 | 0.6 | 1.68893 / 31.16 | element 7 |
| 15 | -29.7442 | 0.303 | air |  |
| 16 | infinity | 0.21 | 1.5168 / 63.88 |  |
| 17 | infinity | 0.2 | air |  |
| 18 | infinity | 0.5 | 1.5168 / 63.88 |  |
| 19 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 1.9663 | 7.57948E-04 | -5.54924E-06 | -5.41331E-06 | 3.88224E-07 |
| 4 | 4 | 4.03158E-05 | -7.41052E-05 | -7.73247E-07 | 1.43586E-07 |
| 6 | -0.1216 | -1.77737E-03 | -1.44113E-04 | -5.7458E-06 | 0 |
| 13 | 4.5518 | 8.74312E-04 | -5.8109E-05 | 4.65809E-06 | -9.31475E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.2 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 1.57 | mm | 0.00628 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.5 deg, position 1 | 2.9 | mm | 0.058 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 8.65 | mm | 0.0346 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 1.57 | mm | 0.00628 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.14 deg, position 2 | 3.25 | mm | 0.065 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 17.8 | mm | 0.0712 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.57 | mm | 0.0089 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.37 deg, position 3 | 3.25 | mm | 0.065 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
