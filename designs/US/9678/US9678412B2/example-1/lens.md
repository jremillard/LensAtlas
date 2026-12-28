# Zoom lens, 17 elements, 23.77 to 17.2 mm, f/2.5

- lens: US9678412B2/example-1
- source: US9678412B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 23.77 to 17.2
- f_number: 2.5
- half_field_deg: 25.52 to 33.41
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta, Inc. from the patent "Projection lens system having magnification
changing function and projector". It has 17 elements with spherical surfaces only. The focal length
is 23.77 to 17.2 mm at f/2.5, with a half field of 25.52 to 33.41 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 10260 from surface 1.
- Stop: surface 24.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d13 | d17 | d24 | d34 |
|---|---|---|---|---|---|---|---|---|
| 1 | 23.77 | 2.5 | 25.52 | 37.93 | 7.01 | 16.26 | 24.48 | 13.18 |
| 2 | 20.22 | 2.5 | 29.31 | 35.17 | 16.68 | 9.36 | 31.25 | 6.41 |
| 3 | 17.2 | 2.5 | 33.41 | 26.84 | 31.62 | 2.74 | 37.27 | 0.4 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 84.54 | 3.66 | 1.67 / 47.2 | element 1 |
| 3 | 37.43 | 14.91 | air |  |
| 4 | 253.14 | 2.97 | 1.5638 / 60.83 | element 2 |
| 5 | 52.45 | 14.62 | air |  |
| 6 | -3691.81 | 8.32 | 1.5317 / 48.84 | element 3 |
| 7 | -63.87 | 0.2 | air |  |
| 8 | 3809.96 | 2.9 | 1.7408 / 27.76 | element 4 |
| 9 | 86.61 | d9 | air |  |
| 10 | -287.9 | 7.34 | 1.5168 / 64.2 | element 5 |
| 11 | -43.53 | 0.51 | air |  |
| 12 | -55.68 | 2.48 | 1.4875 / 70.44 | element 6 |
| 13 | 70.97 | d13 | air |  |
| 14 | 2270.2 | 6.74 | 1.5638 / 60.83 | element 7 |
| 15 | -63.42 | 21.08 | air |  |
| 16 | 42.76 | 5.69 | 1.5168 / 64.2 | element 8 |
| 17 | -1143.25 | d17 | air |  |
| 18 | -129.81 | 1.36 | 1.497 / 81.61 | element 9 |
| 19 | 28.96 | 7.21 | air |  |
| 20 | -56.23 | 1.25 | 1.497 / 81.61 | element 10 |
| 21 | -460.62 | 2.42 | air |  |
| 22 | 53.86 | 4.63 | 1.6889 / 31.16 | element 11 |
| 23 | -1483.86 | 9.67 | air |  |
| 24 | infinity | d24 | air | stop |
| 25 | -293.59 | 6.49 | 1.497 / 81.61 | element 12 |
| 26 | -29.94 | 2.75 | air |  |
| 27 | -26.99 | 1.86 | 1.7859 / 43.93 | element 13 |
| 28 | 229.63 | 0.2 | air |  |
| 29 | 70.04 | 8.75 | 1.497 / 81.61 | element 14 |
| 30 | -44.59 | 0.2 | air |  |
| 31 | 98.69 | 1.95 | 1.834 / 37.35 | element 15 |
| 32 | 41.85 | 2.78 | air |  |
| 33 | 52.77 | 9.13 | 1.497 / 81.61 | element 16 |
| 34 | -72.71 | d34 | air |  |
| 35 | 84.05 | 5.07 | 1.497 / 81.61 | element 17 |
| 36 | -171.01 | 10.5 | air |  |
| 37 | infinity | 70 | 1.5168 / 64.2 |  |
| 38 | infinity | 5 | air |  |
| 39 | infinity | 3 | 1.4875 / 70.44 |  |
| 40 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23.77 | mm | 0.0951 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 64.17 | mm | 0.257 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 25.52 deg, position 1 | 11.35 | mm | 0.227 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 20.22 | mm | 0.0809 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 64.17 | mm | 0.257 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 29.31 deg, position 2 | 11.35 | mm | 0.227 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 17.2 | mm | 0.0688 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 64.17 | mm | 0.257 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 33.41 deg, position 3 | 11.35 | mm | 0.227 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, object
  distance.
- The spacings are for projection onto a screen 10260 mm from surface 1.
- **Doubtful values** `ih_1` (no ray gets through), `ih_2` (no ray gets through), `ih_3` (no ray
  gets through): the calculator returns no chief ray with a finite screen (the zero-thickness
  surface 1 stops its solver); traced in small steps the ray lands at 11.22/11.19/11.17 for printed
  11.35 (distortion).
