# Zoom lens, 8 elements, 4.94 to 19.34 mm, f/2.05 to 4.88

- lens: US9195032B2/example-8
- source: US9195032B2
- example: Example 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.94 to 19.34
- f_number: 2.05 to 4.88
- half_field_deg: 40.58 to 11.79
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus equipped with zoom lens
with bent optical path". It has 8 elements and 6 aspheric surfaces. The focal length is 4.94 to
19.34 mm at f/2.05 to 4.88, with a half field of 40.58 to 11.79 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 4.94 | 2.05 | 40.575 | 17.85 | 3.1 | 2.49 | 2.39 |
| 2 | 9.64 | 3.26 | 23.15 | 10.06 | 1.32 | 13.37 | 1.07 |
| 3 | 19.34 | 4.88 | 11.795 | 1.1 | 3.88 | 20.34 | 0.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -52.305 | 0.71 | 1.76802 / 49.24 | element 1, asphere |
| 2 | 6.467 | 2.16 | air | asphere |
| 3 | infinity | 9.23 | 1.801 / 34.97 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 29.807 | 1.58 | 1.92286 / 20.88 | element 2 |
| 6 | 132.862 | d6 | air | asphere |
| 7 | infinity | 0.5 | air | stop |
| 8 | 7.246 | 3.7 | 1.497 / 81.61 | element 3, asphere |
| 9 | -19.668 | 0.2 | air | asphere |
| 10 | 11.75 | 2.67 | 1.51633 / 64.14 | element 4 |
| 11 | -27.348 | 0.7 | 1.883 / 40.76 | element 5 |
| 12 | 5.959 | 0.55 | air |  |
| 13 | 7.727 | 2 | 1.497 / 81.61 | element 6 |
| 14 | -16.318 | d14 | air |  |
| 15 | 26.921 | 1.3 | 1.51633 / 64.14 | element 7 |
| 16 | 7.261 | d16 | air |  |
| 17 | 47.587 | 1.53 | 1.7432 / 49.34 | element 8 |
| 18 | -17.513 | d18 | air | asphere |
| 19 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.4 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -3.77568E-04 | 9.9517E-06 | -2.18102E-07 | 2.52245E-09 |
| 2 | 0 | -9.59409E-04 | 1.72985E-06 | -2.39562E-07 | 0 |
| 6 | 0 | -1.14666E-05 | 3.16621E-07 | 0 | 0 |
| 8 | 0 | -2.2301E-04 | -2.43373E-06 | -1.92718E-08 | 0 |
| 9 | 0 | 2.56903E-04 | -3.06037E-06 | 7.76664E-08 | 0 |
| 18 | 0 | 6.61551E-04 | -1.30525E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.94 | mm | 0.0198 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 3.7 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.575 deg, position 1 | 3.67 | mm | 0.0734 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 9.64 | mm | 0.0386 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 2.31 | mm | 0.00924 | printed | TABLE-US-00008 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 23.15 deg, position 2 | 4.16 | mm | 0.0832 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 19.34 | mm | 0.0774 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.77 | mm | 0.00967 | printed | TABLE-US-00008 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.795 deg, position 3 | 4.16 | mm | 0.0832 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `bf_3` (calculated 1.7591): printed BF does not follow exactly from the
  2-decimal table spaces (paraxial focus differs by 0.01-0.05).
