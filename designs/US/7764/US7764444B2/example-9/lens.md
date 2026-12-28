# Zoom lens, 5 elements, 5.77 to 22.2 mm, f/3.04 to 6

- lens: US7764444B2/example-9
- source: US7764444B2
- example: Example 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.77 to 22.2
- f_number: 3.04 to 6
- half_field_deg: 38.19 to 9.88
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Three-unit zoom lens system and image pickup
apparatus using the same". It has 5 elements and 5 aspheric surfaces. The focal length is 5.77 to
22.2 mm at f/3.04 to 6, with a half field of 38.19 to 9.88 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 5.77 | 3.04 | 38.185 | 20.24 | 3.81 | 3.2 |
| 2 | 11 | 4.05 | 19.575 | 8.65 | 2.2 | 8.85 |
| 3 | 22.2 | 6 | 9.875 | 1.4 | 16.16 | 3.3 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -33.484 | 0.5 | 1.834 / 37.16 | element 1 |
| 2 | 5.595 | 1.42 | air | asphere |
| 3 | 11.01 | 2 | 2.00069 / 25.46 | element 2 |
| 4 | 107.688 | d4 | air |  |
| 5 | infinity | -0.51 | air | stop |
| 6 | 4.3 | 4.19 | 1.53113 / 55.3 | element 3, asphere |
| 7 | -9.02 | 0.1 | air |  |
| 8 | -14.233 | 0.7 | 1.84666 / 23.78 | element 4 |
| 9 | 17.259 | 0.46 | air | asphere |
| 10 | infinity | d10 | air |  |
| 11 | 50.115 | 2.44 | 1.53113 / 55.3 | element 5, asphere |
| 12 | 29.672 | d12 | air | asphere |
| 13 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 14 | infinity | 0.5 | air |  |
| 15 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.45 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.07 | 1.04782E-04 | -9.4246E-07 | -2.19062E-08 | -1.45852E-10 |
| 6 | -0.344 | 2.04765E-04 | 1.98087E-05 | -6.19156E-07 | -4.4294E-10 |
| 9 | 0 | 2.52512E-03 | 1.8733E-04 | -6.26204E-06 | 3.08865E-06 |
| 11 | 0 | 5.64501E-05 | -1.07705E-05 | 7.149E-07 | 0 |
| 12 | 0 | 2.86668E-04 | -8.42968E-05 | 7.45066E-06 | -2.2348E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.77 | mm | 0.0231 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.81 | mm | 0.0192 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.185 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 11 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 10.46 | mm | 0.0418 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 22.2 | mm | 0.0888 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.91 | mm | 0.0196 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf_3` (calculated 4.96457): printed BF 4.91 equals the table spaces at tele;
  the paraxial focus of the rounded data is 4.965.
