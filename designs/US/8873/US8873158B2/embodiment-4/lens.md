# Zoom lens, 6 elements, 4.43 to 21 mm, f/2.66 to 6.01

- lens: US8873158B2/embodiment-4
- source: US8873158B2
- example: Numerical Embodiment 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.43 to 21
- f_number: 2.66 to 6.01
- half_field_deg: 42.54 to 10.47
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 6 elements and 7 aspheric surfaces. The focal length is 4.43 to 21 mm at f/2.66
to 6.01, with a half field of 42.54 to 10.47 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 4.43 | 2.66 | 42.54 | 13.71 | 3.78 | 3.78 |
| 2 | 10.96 | 4.49 | 19.87 | 3.58 | 11.3 | 3.59 |
| 3 | 21 | 6.01 | 10.47 | 0.3 | 22.58 | 3.3 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.823 | 0.7 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 4.942 | 1.57 | air | asphere |
| 3 | 8.165 | 1.6 | 2.14352 / 17.8 | element 2 |
| 4 | 12.516 | d4 | air |  |
| 5 | 4.276 | 2 | 1.85135 / 40.1 | element 3, asphere |
| 6 | -69.577 | 0.5 | 1.84666 / 23.9 | element 4 |
| 7 | 3.93 | 0.86 | air |  |
| 8 | 14.422 | 1.3 | 1.6935 / 53.2 | element 5, asphere |
| 9 | -13.292 | 0.5 | air | asphere |
| 10 | infinity | d10 | air | stop |
| 11 | 32.703 | 1.4 | 1.58313 / 59.4 | element 6, asphere |
| 12 | -25.889 | d12 | air | asphere |
| 13 | infinity | 0.3 | 1.51633 / 64.1 |  |
| 14 | infinity | 0.52 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -7.60738 | -2.51609E-04 | 3.30714E-06 | 2.76967E-08 | -2.09909E-10 | -8.28712E-12 |
| 2 | -0.958544 | 1.13637E-04 | -3.36396E-06 | -6.19198E-08 | 3.35657E-08 | -7.26049E-10 |
| 5 | -0.551061 | 2.56388E-04 | 7.94199E-07 | 2.16781E-06 | -1.77496E-07 | 0 |
| 8 | -39.6218 | 1.23838E-03 | -6.66587E-05 | -2.1545E-05 | 6.59771E-06 | 0 |
| 9 | -4.23984 | -3.06864E-04 | 9.6064E-05 | -3.20785E-05 | 6.66292E-06 | 0 |
| 11 | 10.609 | 1.1068E-04 | 5.9435E-07 | -2.71313E-07 | 0 | 0 |
| 12 | -109.268 | -4.06311E-04 | 2.57025E-05 | -7.4134E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.43 | mm | 0.0177 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.5 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.54 deg, position 1 | 3.41 | mm | 0.0682 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 10.96 | mm | 0.0438 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.31 | mm | 0.0172 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 19.87 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 21 | mm | 0.084 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.02 | mm | 0.0161 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.47 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `bf_3` (calculated 3.97315): BF is d14 + 0.8/1.51633 + d16 as printed; the
  paraxial focus of the rounded data differs slightly.
