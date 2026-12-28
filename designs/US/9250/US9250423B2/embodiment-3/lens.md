# Zoom lens, 12 elements, 45.401 to 144.001 mm, f/4.16 to 5.75

- lens: US9250423B2/embodiment-3
- source: US9250423B2
- example: Embodiment 3, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 45.401 to 144.001
- f_number: 4.16 to 5.75
- half_field_deg: 13.43 to 4.27
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Zoom lens
system, interchangeable lens apparatus and camera system". It has 12 elements and 2 aspheric
surfaces. The focal length is 45.401 to 144.001 mm at f/4.16 to 5.75, with a half field of 13.43 to
4.27 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d16 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 45.4005 | 4.16037 | 13.4268 | 4.4176 | 17.4988 | 1.5617 | 16.5255 | 0.45 |
| 2 | 80.8562 | 5.15805 | 7.5308 | 21.5229 | 8.1418 | 3.6506 | 16.7265 | 7.5169 |
| 3 | 144.0012 | 5.75168 | 4.2732 | 42.5108 | 0.6596 | 2.0432 | 21.1207 | 12.2123 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.2982 | 1.1 | 1.834 / 37.3 | element 1 |
| 2 | 32.63 | 4.3425 | 1.48749 / 70.4 | element 2 |
| 3 | -235.225 | d3 | air |  |
| 4 | -139.2192 | 0.7 | 1.8061 / 33.3 | element 3 |
| 5 | 16.4864 | 2.2197 | 1.94595 / 18 | element 4 |
| 6 | 51.1151 | 1.1363 | air |  |
| 7 | -61.7451 | 0.7 | 1.72825 / 28.3 | element 5 |
| 8 | 78.4439 | d8 | air |  |
| 9 | 20.6996 | 3.0989 | 1.80998 / 40.9 | element 6 |
| 10 | -113.5913 | 0.715 | air | asphere |
| 11 | 13.88 | 3.4855 | 1.72916 / 54.7 | element 7 |
| 12 | -114.7639 | 1.3494 | 2.001 / 29.1 | element 8 |
| 13 | 11.2359 | 3.8569 | air |  |
| 14 | infinity | 1.5 | air | stop |
| 15 | 22.3782 | 3.349 | 1.5176 / 63.5 | element 9 |
| 16 | -90.3106 | d16 | air | asphere |
| 17 | 40.3932 | 0.6 | 1.7725 / 49.6 | element 10 |
| 18 | 17.0638 | d18 | air |  |
| 19 | -21.417 | 0.7 | 1.48749 / 70.4 | element 11 |
| 20 | -46.6844 | d20 | air |  |
| 21 | -66.8239 | 2.2364 | 1.84666 / 23.8 | element 12 |
| 22 | -27.3195 | 19.0847 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 1.25211E-05 | -8.48582E-09 | -1.05629E-10 | 4.12001E-13 |
| 16 | 0 | 1.28377E-05 | -2.64327E-07 | 9.90524E-09 | -1.19349E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 45.4005 | mm | 0.182 | printed | TABLE-US-00010 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 13.4268 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 80.8562 | mm | 0.323 | printed | TABLE-US-00010 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 7.5308 deg, position 2 | 10.815 | mm | 0.216 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 144.0012 | mm | 0.576 | printed | TABLE-US-00010 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.2732 deg, position 3 | 10.815 | mm | 0.216 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
