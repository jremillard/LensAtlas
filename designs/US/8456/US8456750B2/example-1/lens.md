# Zoom lens, 6 elements, 4.066 to 16.287 mm, f/2.89 to 6.58

- lens: US8456750B2/example-1
- source: US8456750B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.066 to 16.287
- f_number: 2.89 to 6.58
- half_field_deg: 40.34 to 11.28
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and zoom lens
manufacturing method". It has 6 elements and 4 aspheric surfaces. The focal length is 4.066 to
16.287 mm at f/2.89 to 6.58, with a half field of 40.34 to 11.28 degrees. The table gives 3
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

| position | focal length | F-number | half field (deg) | d4 | d10 |
|---|---|---|---|---|---|
| 1 | 4.066 | 2.89 | 40.34 | 10.235 | 4.634 |
| 2 | 8.138 | 4.11 | 22.19 | 3.777 | 9.057 |
| 3 | 16.287 | 6.58 | 11.28 | 0.55 | 17.907 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -64.7052 | 0.7 | 1.755 / 52.3 | element 1 |
| 2 | 4.0284 | 1.15 | air |  |
| 3 | 10.1654 | 1.75 | 1.6074 / 27 | element 2, asphere |
| 4 | -78.7392 | d4 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 4.841 | 1.6 | 1.76802 / 49.2 | element 3, asphere |
| 7 | -6.5341 | 0.4 | 1.84666 / 23.8 | element 4 |
| 8 | -18.0569 | 0.1 | air |  |
| 9 | 5.399 | 1 | 1.6074 / 27 | element 5 |
| 10 | 2.648 | d10 | air |  |
| 11 | 32.1069 | 1.55 | 1.5311 / 56 | element 6 |
| 12 | -10.9293 | 1.422 | air | asphere |
| 13 | infinity | 0.71 | 1.5168 / 64.1 |  |
| 14 | infinity | 0.9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 7.376 | 1.4185E-05 | -8.9566E-05 | 2.5963E-06 | -4.9331E-07 |
| 4 | 0 | -6.7661E-04 | -9.6376E-06 | -1.1201E-05 | 4.5821E-07 |
| 6 | -0.404 | -8.2878E-04 | 7.8992E-06 | -4.2921E-06 | 1E-15 |
| 12 | 0 | 4.1828E-04 | -6.7654E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.066 | mm | 0.0163 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 2.79 | mm | 0.0112 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.34 deg, position 1 | 2.9 | mm | 0.058 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 8.138 | mm | 0.0326 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 2.79 | mm | 0.0112 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 22.19 deg, position 2 | 3.25 | mm | 0.065 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 16.287 | mm | 0.0651 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 2.79 | mm | 0.0112 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.28 deg, position 3 | 3.25 | mm | 0.065 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
