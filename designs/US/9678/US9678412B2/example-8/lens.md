# Zoom lens, 18 elements, 23.7 to 17.15 mm, f/2.5

- lens: US9678412B2/example-8
- source: US9678412B2
- example: Example 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 23.7 to 17.15
- f_number: 2.5
- half_field_deg: 25.59 to 33.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta, Inc. from the patent "Projection lens system having magnification
changing function and projector". It has 18 elements with spherical surfaces only. The focal length
is 23.7 to 17.15 mm at f/2.5, with a half field of 25.59 to 33.5 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 10450 from surface 1.
- Stop: surface 26.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d13 | d17 | d21 | d26 | d36 |
|---|---|---|---|---|---|---|---|---|
| 1 | 23.7 | 2.5 | 25.59 | 7.61 | 7.35 | 32.96 | 17.22 | 6.88 |
| 2 | 20.16 | 2.5 | 29.38 | 25.26 | 4.8 | 17.85 | 20.49 | 3.6 |
| 3 | 17.15 | 2.5 | 33.5 | 40.09 | 3.88 | 3.95 | 23.1 | 1 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 141.53 | 3.66 | 1.6385 / 55.45 | element 1 |
| 3 | 33.93 | 18.16 | air |  |
| 4 | -627.7 | 2.91 | 1.6031 / 60.69 | element 2 |
| 5 | 79.73 | 5.25 | air |  |
| 6 | 694.43 | 8.22 | 1.7408 / 27.76 | element 3 |
| 7 | -73.82 | 6.91 | air |  |
| 8 | 112.53 | 2.62 | 1.8052 / 25.46 | element 4 |
| 9 | 39.49 | 14.9 | air |  |
| 10 | 84.43 | 15.41 | 1.5168 / 64.2 | element 5 |
| 11 | -41.38 | 1 | air |  |
| 12 | -109.83 | 2.36 | 1.6031 / 60.69 | element 6 |
| 13 | 49.19 | d13 | air |  |
| 14 | 1538.65 | 5.25 | 1.5168 / 64.2 | element 7 |
| 15 | -65.39 | 28.58 | air |  |
| 16 | -43.69 | 1.98 | 1.7234 / 37.99 | element 8 |
| 17 | -2165.25 | d17 | air |  |
| 18 | -208.65 | 7.79 | 1.5174 / 52.15 | element 9 |
| 19 | -36.96 | 1 | air |  |
| 20 | 62.26 | 5.74 | 1.5168 / 64.2 | element 10 |
| 21 | -675.14 | d21 | air |  |
| 22 | -100.6 | 1.65 | 1.497 / 81.61 | element 11 |
| 23 | 32.9 | 2.41 | air |  |
| 24 | 36.44 | 4.22 | 1.699 / 30.05 | element 12 |
| 25 | 307.65 | 7.52 | air |  |
| 26 | infinity | d26 | air | stop |
| 27 | -193.78 | 4.68 | 1.497 / 81.61 | element 13 |
| 28 | -30.48 | 2.51 | air |  |
| 29 | -27.05 | 1.51 | 1.8061 / 40.73 | element 14 |
| 30 | 112.25 | 8.29 | air |  |
| 31 | 61.09 | 8.48 | 1.497 / 81.61 | element 15 |
| 32 | -45.39 | 0.2 | air |  |
| 33 | 743.65 | 2.18 | 1.834 / 37.35 | element 16 |
| 34 | 41.64 | 3.4 | air |  |
| 35 | 58.38 | 8.77 | 1.497 / 81.61 | element 17 |
| 36 | -60.02 | d36 | air |  |
| 37 | 62.16 | 6.68 | 1.497 / 81.61 | element 18 |
| 38 | -136.99 | 10.21 | air |  |
| 39 | infinity | 70 | 1.5168 / 64.2 |  |
| 40 | infinity | 5 | air |  |
| 41 | infinity | 3 | 1.4875 / 70.44 |  |
| 42 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23.7 | mm | 0.0948 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 63.88 | mm | 0.256 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 25.59 deg, position 1 | 11.35 | mm | 0.227 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 20.16 | mm | 0.0806 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 63.88 | mm | 0.256 | printed | TABLE-US-00008 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 29.38 deg, position 2 | 11.35 | mm | 0.227 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 17.15 | mm | 0.0686 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 63.88 | mm | 0.256 | printed | TABLE-US-00008 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 33.5 deg, position 3 | 11.35 | mm | 0.227 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, object
  distance.
- The spacings are for projection onto a screen 10450 mm from surface 1.
- **Doubtful values** `ih_1` (no ray gets through), `ih_2` (no ray gets through), `ih_3` (no ray
  gets through): the calculator returns no chief ray with a finite screen (the zero-thickness
  surface 1 stops its solver); traced in small steps the ray lands at 11.36/11.29/11.17 for printed
  11.35 (distortion).
