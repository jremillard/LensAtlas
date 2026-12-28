# Zoom lens, 5 elements, 4.066 to 16.424 mm, f/3.04 to 6.91

- lens: US8456750B2/example-4
- source: US8456750B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.066 to 16.424
- f_number: 3.04 to 6.91
- half_field_deg: 40.01 to 11.19
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and zoom lens
manufacturing method". It has 5 elements and 3 aspheric surfaces. The focal length is 4.066 to
16.424 mm at f/3.04 to 6.91, with a half field of 40.01 to 11.19 degrees. The table gives 3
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
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 4.066 | 3.04 | 40.01 | 10.427 | 3.343 | 2.589 |
| 2 | 8.172 | 4.33 | 22.17 | 3.733 | 7.784 | 2.667 |
| 3 | 16.424 | 6.91 | 11.19 | 0.402 | 16.859 | 2.826 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -50 | 0.7 | 1.741 / 52.7 | element 1 |
| 2 | 4.4218 | 1.35 | air |  |
| 3 | 12.9385 | 1.6 | 1.632 / 23 | element 2 |
| 4 | -89.3093 | d4 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 3.8098 | 1.6 | 1.59252 / 67.9 | element 3, asphere |
| 7 | -10.9002 | 0.1 | air | conic |
| 8 | 9.2735 | 1.2 | 1.632 / 23 | element 4 |
| 9 | 3.1427 | d9 | air | conic |
| 10 | -109.329 | 1.55 | 1.5311 / 56 | element 5 |
| 11 | -8.8801 | d11 | air | asphere |
| 12 | infinity | 0.8 | 1.5168 / 63.9 |  |
| 13 | infinity | 0.84 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -1.0878E-03 | 1.1513E-05 | -4.1891E-06 | 5.2157E-08 |
| 6 | 0.344 | -2.6647E-03 | -1.0021E-04 | -1.6362E-05 | 1E-15 |
| 7 | -10 | 0 | 0 | 0 | 0 |
| 9 | 0.506 | 0 | 0 | 0 | 0 |
| 11 | 0 | 4.3501E-04 | -5.2703E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.066 | mm | 0.0163 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 3.957 | mm | 0.0158 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.01 deg, position 1 | 2.9 | mm | 0.058 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 8.172 | mm | 0.0327 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.035 | mm | 0.0161 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 22.17 deg, position 2 | 3.25 | mm | 0.065 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 16.424 | mm | 0.0657 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.194 | mm | 0.0168 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.19 deg, position 3 | 3.25 | mm | 0.065 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `bf_3` (calculated 4.17278): printed air BF equals the table spaces; the
  paraxial focus of the rounded table differs by a few hundredths.
