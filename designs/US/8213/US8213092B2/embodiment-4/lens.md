# Zoom lens, 8 elements, 4.63 to 34.8 mm, f/2.32 to 7

- lens: US8213092B2/embodiment-4
- source: US8213092B2
- example: Numerical Embodiment 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.63 to 34.8
- f_number: 2.32 to 7
- half_field_deg: 35.47 to 6.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 8 elements and 4 aspheric surfaces. The focal length is 4.63 to 34.8 mm
at f/2.32 to 7, with a half field of 35.47 to 6.35 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d13 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 4.63 | 2.32 | 35.47 | 33.58 | 2.8 | 3 | 2.02 |
| 2 | 15.94 | 3.92 | 13.66 | 5.9 | 7.75 | 7.89 | 4.69 |
| 3 | 34.8 | 7 | 6.35 | 0.91 | 16.47 | 14.35 | 2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -162.863 | 1.3 | 1.8044 / 39.6 | element 1, asphere |
| 2 | 7.102 | 3.49 | air | asphere |
| 3 | 13.662 | 2.1 | 1.92286 / 18.9 | element 2 |
| 4 | 27.056 | d4 | air |  |
| 5 | infinity | -0.6 | air | stop |
| 6 | 10.394 | 2.5 | 1.7725 / 49.6 | element 3, asphere |
| 7 | -372.713 | 0.38 | air | asphere |
| 8 | 8.427 | 2.75 | 1.6968 / 55.5 | element 4 |
| 9 | -34.261 | 0.85 | 2.0033 / 28.3 | element 5 |
| 10 | 6.1 | 1.3 | air |  |
| 11 | 32.425 | 1.4 | 1.65844 / 50.9 | element 6 |
| 12 | -14.259 | 0 | air |  |
| 13 | infinity | d13 | air |  |
| 14 | -17.191 | 0.6 | 1.7725 / 49.6 | element 7 |
| 15 | 269.381 | 0.2 | air |  |
| 16 | infinity | d16 | air |  |
| 17 | 14.955 | 2 | 1.6968 / 55.5 | element 8 |
| 18 | -41.512 | d18 | air |  |
| 19 | infinity | 1.3 | 1.51633 / 64.1 |  |
| 20 | infinity | 0.64 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1478.77 | 1.3681E-04 | -1.41587E-06 | 7.02723E-09 | -2.77548E-11 |
| 2 | -1.10984 | 3.86968E-04 | -1.24593E-06 | 3.82518E-08 | 8.937E-10 |
| 6 | -0.0839199 | -6.60935E-05 | 2.3419E-06 | 4.23575E-10 | 1.40642E-09 |
| 7 | -11593.5 | -2.29947E-05 | 3.17467E-06 | 8.2863E-08 | -1.02169E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.63 | mm | 0.0185 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.64 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.47 deg, position 1 | 3.3 | mm | 0.066 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 15.94 | mm | 0.0638 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.64 | mm | 0.00797 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 13.66 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 34.8 | mm | 0.139 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.64 | mm | 0.0174 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.35 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `bf_1` (calculated 0.647379), `bf_2` (calculated 0.627636): printed BF 0.64 is
  a fixed nominal value for all positions; the paraxial focus of the rounded table differs slightly.
- **Doubtful values** `ih_1` (calculated 2.80754), `ih_2` (calculated 3.79221): the printed height
  is that without distortion.
