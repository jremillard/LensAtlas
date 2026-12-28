# Zoom lens, 12 elements, 5.12 to 68.25 mm, f/3.21 to 6.08

- lens: US8107171B2/embodiment-1
- source: US8107171B2
- example: Numerical Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.12 to 68.25
- f_number: 3.21 to 6.08
- half_field_deg: 37.59 to 3.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 12 elements and 3 aspheric surfaces. The focal length is 5.12 to 68.25
mm at f/3.21 to 6.08, with a half field of 37.59 to 3.2 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d20 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.12 | 3.21 | 37.59 | 0.95 | 15.79 | 1.9 | 2.51 | 5.52 |
| 2 | 17.53 | 4.62 | 12.51 | 11.54 | 4.21 | 2.57 | 3.39 | 12.48 |
| 3 | 68.25 | 6.08 | 3.2 | 25.33 | 0.71 | 3.04 | 18.85 | 5.84 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.198 | 0.9 | 1.84666 / 23.9 | element 1 |
| 2 | 28.488 | 2.5 | 1.497 / 81.5 | element 2 |
| 3 | 539.546 | 0.2 | air |  |
| 4 | 27.858 | 1.95 | 1.6968 / 55.5 | element 3 |
| 5 | 130.634 | d5 | air |  |
| 6 | -142.993 | 1.03 | 1.85135 / 40.1 | element 4 |
| 7 | 5.724 | 2.27 | air | asphere |
| 8 | -32.718 | 0.6 | 1.804 / 46.6 | element 5 |
| 9 | 20.754 | 0.2 | air |  |
| 10 | 10.63 | 1.4 | 1.94595 / 18 | element 6 |
| 11 | 41.156 | d11 | air |  |
| 12 | 7.79 | 1.4 | 1.58313 / 59.4 | element 7, asphere |
| 13 | -42.498 | 0.92 | air | asphere |
| 14 | infinity | 1.48 | air | stop |
| 15 | 14.621 | 0.6 | 1.94595 / 18 | element 8 |
| 16 | 7.752 | 0.51 | air |  |
| 17 | 38.232 | 1.45 | 1.60311 / 60.6 | element 9 |
| 18 | -10.112 | d18 | air |  |
| 19 | -22.588 | 0.5 | 1.48749 / 70.2 | element 10 |
| 20 | 23.874 | d20 | air |  |
| 21 | 15.072 | 2 | 1.6968 / 55.5 | element 11 |
| 22 | -42.895 | 0.6 | 1.72825 / 28.5 | element 12 |
| 23 | 240.459 | d23 | air |  |
| 24 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 25 | infinity | 0.9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -1.12918 | 7.09263E-04 | 1.64697E-05 | -3.81294E-07 | 1.794016E-08 |
| 12 | -1.22101 | 4.95648E-05 | 7.55352E-06 | 3.03893E-06 | -1.83896E-07 |
| 13 | -136.363 | 9.00236E-07 | 2.00697E-05 | 2.2007E-06 | -1.36759E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.12 | mm | 0.0205 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.85 | mm | 0.0274 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.59 deg, position 1 | 3.33 | mm | 0.0666 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 17.53 | mm | 0.0701 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 13.9 | mm | 0.0556 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 12.51 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 68.25 | mm | 0.273 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 7.26 | mm | 0.0341 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.2 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, aspheric terms.
- **Doubtful value** `bf_1` (calculated 6.95109): printed BF 6.85 is inconsistent with d23=5.52 and
  the total length 48.61; it should be 6.95.
