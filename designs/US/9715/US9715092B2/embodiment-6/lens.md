# Zoom lens, 10 elements, 1.94 to 9.71 mm, f/1.6 to 3.5

- lens: US9715092B2/embodiment-6
- source: US9715092B2
- example: Embodiment 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1.94 to 9.71
- f_number: 1.6 to 3.5
- half_field_deg: 95.84 to 23.68
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 10 elements and 2 aspheric surfaces. The focal length is 1.94 to 9.71 mm
at f/1.6 to 3.5, with a half field of 95.84 to 23.68 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d16 | d18 |
|---|---|---|---|---|---|---|
| 1 | 1.94 | 1.6 | 95.84 | 27.47 | 1.5 | 3.16 |
| 2 | 2.74 | 1.76 | 94.98 | 17.71 | 3.27 | 3.67 |
| 3 | 9.71 | 3.5 | 23.68 | 1.5 | 12.22 | 14.43 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.302 | 1.3 | 1.788 / 47.4 | element 1 |
| 2 | 12.687 | 5.24 | air |  |
| 3 | 35.463 | 0.9 | 1.788 / 47.4 | element 2 |
| 4 | 7.891 | 9.33 | air |  |
| 5 | -18.952 | 0.55 | 1.755 / 52.3 | element 3 |
| 6 | 23.066 | 0.15 | air |  |
| 7 | 19.962 | 1.75 | 1.95906 / 17.5 | element 4 |
| 8 | 455.674 | d8 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | 14.477 | 5.55 | 1.6935 / 53.2 | element 5, asphere |
| 11 | -45.648 | 3.22 | air | asphere |
| 12 | 46.602 | 0.45 | 1.84666 / 23.8 | element 6 |
| 13 | 10.603 | 3.14 | 1.497 / 81.5 | element 7 |
| 14 | -18.163 | 0.15 | air |  |
| 15 | 247.748 | 1.21 | 1.497 / 81.5 | element 8 |
| 16 | -28.226 | d16 | air |  |
| 17 | -51.679 | 0.8 | 1.7725 / 49.6 | element 9 |
| 18 | 95.706 | d18 | air |  |
| 19 | 15.297 | 2.66 | 1.497 / 81.5 | element 10 |
| 20 | -38.203 | 2 | air |  |
| 21 | infinity | 2 | 1.51633 / 64.1 |  |
| 22 | infinity | 1.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0.198402 | -5.14881E-05 | 8.07605E-09 | 1.00915E-09 | -6.08754E-12 |
| 11 | 0 | 9.74683E-05 | -2.01144E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.94 | mm | 0.00776 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.82 | mm | 0.0193 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 2.74 | mm | 0.011 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.82 | mm | 0.0193 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 9.71 | mm | 0.0388 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.82 | mm | 0.0193 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 23.68 deg, position 3 | 4 | mm | 0.08 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Image height 2.83 mm at position 1: a field angle of 90 degrees or more can not be set up as an
  angle.
- Image height 4 mm at position 2: a field angle of 90 degrees or more can not be set up as an
  angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `bf_3` (calculated 4.79361): the printed spaces give BF 4.82 as stated (2.00 +
  2.00/1.51633 + 1.50); paraxial focus of the rounded data is 4.794.
