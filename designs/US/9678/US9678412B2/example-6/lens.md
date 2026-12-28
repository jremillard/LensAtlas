# Zoom lens, 19 elements, 22.72 to 16.54 mm, f/2.5

- lens: US9678412B2/example-6
- source: US9678412B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 22.72 to 16.54
- f_number: 2.5
- half_field_deg: 26.54 to 34.46
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta, Inc. from the patent "Projection lens system having magnification
changing function and projector". It has 19 elements with spherical surfaces only. The focal length
is 22.72 to 16.54 mm at f/2.5, with a half field of 26.54 to 34.46 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 10070 from surface 1.
- Stop: surface 28.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d13 | d15 | d19 | d28 | d38 |
|---|---|---|---|---|---|---|---|---|
| 1 | 22.72 | 2.5 | 26.54 | 6.64 | 3.69 | 22.61 | 18.01 | 16.52 |
| 2 | 19.38 | 2.5 | 30.36 | 13.7 | 4.41 | 14.83 | 25.84 | 8.69 |
| 3 | 16.54 | 2.5 | 34.46 | 18.4 | 7.24 | 7.29 | 33.53 | 1.01 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 74.19 | 3.62 | 1.7015 / 41.15 | element 1 |
| 3 | 34.36 | 15.88 | air |  |
| 4 | 268.64 | 3.34 | 1.6031 / 60.69 | element 2 |
| 5 | 32.56 | 8.58 | air |  |
| 6 | 55.23 | 14.22 | 1.6129 / 36.96 | element 3 |
| 7 | -73.91 | 0.78 | air |  |
| 8 | 13540.96 | 3.6 | 1.8467 / 23.78 | element 4 |
| 9 | 43.63 | 14.44 | air |  |
| 10 | 164.09 | 17.36 | 1.4875 / 70.44 | element 5 |
| 11 | -35.77 | 4.2 | air |  |
| 12 | -100 | 2.27 | 1.6031 / 60.69 | element 6 |
| 13 | 61.58 | d13 | air |  |
| 14 | -429.94 | 2.07 | 1.6031 / 60.69 | element 7 |
| 15 | 129.83 | d15 | air |  |
| 16 | 356.33 | 4.51 | 1.6727 / 32.17 | element 8 |
| 17 | -86.4 | 24.46 | air |  |
| 18 | 57.92 | 6.15 | 1.6385 / 55.45 | element 9 |
| 19 | -262.96 | d19 | air |  |
| 20 | -92.64 | 1.74 | 1.618 / 63.4 | element 10 |
| 21 | 2816.66 | 7.39 | air |  |
| 22 | 67.95 | 1.51 | 1.6031 / 60.69 | element 11 |
| 23 | 30.78 | 6.85 | air |  |
| 24 | -53.31 | 1.47 | 1.6031 / 60.69 | element 12 |
| 25 | 120.96 | 1.07 | air |  |
| 26 | 59.77 | 4.96 | 1.6129 / 36.96 | element 13 |
| 27 | -60.37 | 4.64 | air |  |
| 28 | infinity | d28 | air | stop |
| 29 | -119.78 | 3.72 | 1.497 / 81.61 | element 14 |
| 30 | -39.88 | 3.51 | air |  |
| 31 | -29.53 | 1.87 | 1.834 / 37.35 | element 15 |
| 32 | -49.34 | 7.64 | air |  |
| 33 | 116.4 | 7.46 | 1.497 / 81.61 | element 16 |
| 34 | -47.31 | 0.2 | air |  |
| 35 | -175.91 | 2.26 | 1.834 / 37.35 | element 17 |
| 36 | 45.71 | 2.61 | air |  |
| 37 | 54.32 | 8.95 | 1.497 / 81.61 | element 18 |
| 38 | -66.16 | d38 | air |  |
| 39 | 69.15 | 5.03 | 1.497 / 81.61 | element 19 |
| 40 | -202.63 | 10.66 | air |  |
| 41 | infinity | 70 | 1.5168 / 64.2 |  |
| 42 | infinity | 5 | air |  |
| 43 | infinity | 3 | 1.4875 / 70.44 |  |
| 44 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.72 | mm | 0.0909 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 64.33 | mm | 0.257 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 26.54 deg, position 1 | 11.35 | mm | 0.227 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 19.38 | mm | 0.0775 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 64.33 | mm | 0.257 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 30.36 deg, position 2 | 11.35 | mm | 0.227 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 16.54 | mm | 0.0662 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 64.33 | mm | 0.257 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 34.46 deg, position 3 | 11.35 | mm | 0.227 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, object
  distance.
- The spacings are for projection onto a screen 10070 mm from surface 1.
- **Doubtful values** `ih_1` (no ray gets through), `ih_2` (no ray gets through), `ih_3` (no ray
  gets through): the calculator returns no chief ray with a finite screen (the zero-thickness
  surface 1 stops its solver); traced in small steps the ray lands at 11.26/11.24/11.17 for printed
  11.35 (distortion).
