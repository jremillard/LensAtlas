# Zoom lens, 19 elements, 22.72 to 16.54 mm, f/2.5

- lens: US9678412B2/example-7
- source: US9678412B2
- example: Example 7, TABLE-US-00007 in text.md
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
- Stop: surface 22.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d13 | d17 | d21 | d28 | d38 |
|---|---|---|---|---|---|---|---|---|
| 1 | 22.72 | 2.5 | 26.54 | 6.01 | 4.88 | 21.67 | 14.11 | 16.49 |
| 2 | 19.38 | 2.5 | 30.36 | 15.93 | 4.22 | 12.42 | 22.2 | 8.4 |
| 3 | 16.54 | 2.5 | 34.46 | 23.31 | 5.95 | 3.31 | 29.58 | 1.02 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 95.96 | 3.67 | 1.6584 / 50.85 | element 1 |
| 3 | 34.32 | 17.59 | air |  |
| 4 | infinity | 3.03 | 1.6031 / 60.69 | element 2 |
| 5 | 51.32 | 13.58 | air |  |
| 6 | -400.44 | 8.45 | 1.6727 / 32.17 | element 3 |
| 7 | -61.84 | 9.44 | air |  |
| 8 | 122.58 | 3.42 | 1.8467 / 23.78 | element 4 |
| 9 | 45.96 | 19.2 | air |  |
| 10 | 185.51 | 13.51 | 1.5168 / 64.2 | element 5 |
| 11 | -41.48 | 14.57 | air |  |
| 12 | -82.46 | 2.17 | 1.5638 / 60.83 | element 6 |
| 13 | 67.01 | d13 | air |  |
| 14 | 299.29 | 5.84 | 1.5182 / 58.96 | element 7 |
| 15 | -41.53 | 2 | air |  |
| 16 | -41.67 | 1.73 | 1.6031 / 60.69 | element 8 |
| 17 | 129.34 | d17 | air |  |
| 18 | 109.72 | 4.13 | 1.6129 / 36.96 | element 9 |
| 19 | -128.8 | 25.42 | air |  |
| 20 | 53.18 | 4 | 1.5182 / 58.96 | element 10 |
| 21 | 732.13 | d21 | air |  |
| 22 | infinity | 3.28 | air | stop |
| 23 | -73.91 | 1.49 | 1.497 / 81.61 | element 11 |
| 24 | 56.97 | 4.51 | air |  |
| 25 | -340.59 | 1.52 | 1.618 / 63.4 | element 12 |
| 26 | 135.45 | 1.27 | air |  |
| 27 | 77.76 | 4.02 | 1.6477 / 33.84 | element 13 |
| 28 | -157.05 | d28 | air |  |
| 29 | -157.41 | 7.4 | 1.497 / 81.61 | element 14 |
| 30 | -31.21 | 2.98 | air |  |
| 31 | -27.91 | 2.43 | 1.8061 / 40.73 | element 15 |
| 32 | -66.79 | 0.2 | air |  |
| 33 | 70.05 | 8.87 | 1.497 / 81.61 | element 16 |
| 34 | -54.3 | 0.2 | air |  |
| 35 | 2102.87 | 2.09 | 1.834 / 37.35 | element 17 |
| 36 | 40.47 | 3.33 | air |  |
| 37 | 50.02 | 8.42 | 1.497 / 81.61 | element 18 |
| 38 | -96.76 | d38 | air |  |
| 39 | 88.1 | 4.38 | 1.497 / 81.61 | element 19 |
| 40 | -212.27 | 10.21 | air |  |
| 41 | infinity | 70 | 1.5168 / 64.2 |  |
| 42 | infinity | 5 | air |  |
| 43 | infinity | 3 | 1.4875 / 70.44 |  |
| 44 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.72 | mm | 0.0909 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 63.87 | mm | 0.255 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 26.54 deg, position 1 | 11.35 | mm | 0.227 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 19.38 | mm | 0.0775 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 63.87 | mm | 0.255 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 30.36 deg, position 2 | 11.35 | mm | 0.227 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 16.54 | mm | 0.0662 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 63.87 | mm | 0.255 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 34.46 deg, position 3 | 11.35 | mm | 0.227 | printed | TABLE-US-00007 or the text next to it |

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
  surface 1 stops its solver); traced in small steps the ray lands at 11.22/11.21/11.18 for printed
  11.35 (distortion).
