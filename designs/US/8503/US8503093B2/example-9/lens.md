# Zoom lens, 6 elements, 3.63 to 16.35 mm, f/2.72 to 6.95

- lens: US8503093B2/example-9
- source: US8503093B2
- example: Example 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.63 to 16.35
- f_number: 2.72 to 6.95
- half_field_deg: 43.33 to 11.24
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and method for
manufacturing zoom lens". It has 6 elements and 5 aspheric surfaces. The focal length is 3.63 to
16.35 mm at f/2.72 to 6.95, with a half field of 43.33 to 11.24 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 3.63 | 2.72 | 43.33 | 10.422 | 2.948 | 1.519 | 0.400847 |
| 2 | 7.7 | 4.07 | 23.06 | 3.57 | 6.712 | 1.635 | 0.405221 |
| 3 | 16.35 | 6.95 | 11.24 | 0.334 | 14.999 | 1.892 | 0.422433 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -102.4852 | 0.7 | 1.755 / 52.3 | element 1 |
| 2 | 4.4036 | 1.25 | air |  |
| 3 | 10.3541 | 1.65 | 1.632 / 23.4 | element 2, asphere |
| 4 | 75.6572 | d4 | air | asphere |
| 5 | 4.5335 | 1.4 | 1.59201 / 67.1 | element 3, asphere |
| 6 | -11.0929 | 0 | air | asphere |
| 7 | infinity | 0.1 | air | stop |
| 8 | 3.8877 | 1.25 | 1.7725 / 49.6 | element 4 |
| 9 | -23.255 | 0.4 | 1.85026 / 32.4 | element 5 |
| 10 | 2.3444 | d10 | air |  |
| 11 | 83.7966 | 1.75 | 1.5311 / 56 | element 6 |
| 12 | -7.4763 | d12 | air | asphere |
| 13 | infinity | 0.71 | 1.5168 / 64.1 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 5.352 | -7.9897E-04 | -6.0381E-05 | 3.8609E-06 | 1.2414E-07 |
| 4 | 0 | -1.1791E-03 | -2.3964E-05 | 2.9507E-06 | 6.63E-08 |
| 5 | -0.165 | -1.178E-03 | 0 | 0 | 0 |
| 6 | 0 | 6.4163E-04 | 0 | 0 | 0 |
| 12 | 0 | 1.3503E-03 | -7.8321E-05 | 2.4062E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.63 | mm | 0.0145 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.33 deg, position 1 | 2.85 | mm | 0.057 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 7.7 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 23.06 deg, position 2 | 3.25 | mm | 0.065 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 16.35 | mm | 0.0654 | printed | TABLE-US-00009 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.24 deg, position 3 | 3.25 | mm | 0.065 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
