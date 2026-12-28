# Zoom lens, 17 elements, 23.71 to 17.14 mm, f/2.5

- lens: US9678412B2/example-4
- source: US9678412B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 23.71 to 17.14
- f_number: 2.5
- half_field_deg: 25.54 to 33.43
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta, Inc. from the patent "Projection lens system having magnification
changing function and projector". It has 17 elements with spherical surfaces only. The focal length
is 23.71 to 17.14 mm at f/2.5, with a half field of 25.54 to 33.43 degrees. The table gives 3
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
| 1 | 23.71 | 2.5 | 25.54 | 31.81 | 6.94 | 15.44 | 23.59 | 10.92 |
| 2 | 20.15 | 2.5 | 29.33 | 28.73 | 16.48 | 8.99 | 29.15 | 5.36 |
| 3 | 17.14 | 2.5 | 33.43 | 20.6 | 30.74 | 2.85 | 34.11 | 0.4 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 73.04 | 3.49 | 1.7234 / 37.99 | element 1 |
| 3 | 35.59 | 14.93 | air |  |
| 4 | 268.21 | 2.84 | 1.7015 / 41.15 | element 2 |
| 5 | 51.93 | 20.55 | air |  |
| 6 | 266.61 | 9.15 | 1.6129 / 36.96 | element 3 |
| 7 | -69.18 | 0.68 | air |  |
| 8 | 303.32 | 2.82 | 1.8467 / 23.78 | element 4 |
| 9 | 70.31 | d9 | air |  |
| 10 | 4120.14 | 7.83 | 1.5168 / 64.2 | element 5 |
| 11 | -45.38 | 0.23 | air |  |
| 12 | -63.82 | 2.43 | 1.6031 / 60.69 | element 6 |
| 13 | 79.68 | d13 | air |  |
| 14 | -991.16 | 5.84 | 1.5168 / 64.2 | element 7 |
| 15 | -56.89 | 18.77 | air |  |
| 16 | 45.82 | 5.35 | 1.6385 / 55.45 | element 8 |
| 17 | 5260.67 | d17 | air |  |
| 18 | -133.56 | 1.38 | 1.437 / 95.1 | element 9 |
| 19 | 25.59 | 8.02 | air |  |
| 20 | -49.49 | 1.48 | 1.437 / 95.1 | element 10 |
| 21 | 342.04 | 0.4 | air |  |
| 22 | 48.92 | 4.19 | 1.7408 / 27.76 | element 11 |
| 23 | 610.68 | 11.99 | air |  |
| 24 | infinity | d24 | air | stop |
| 25 | -557.08 | 6.8 | 1.4875 / 70.44 | element 12 |
| 26 | -30.2 | 2.63 | air |  |
| 27 | -27.51 | 1.86 | 1.8061 / 40.73 | element 13 |
| 28 | 222.05 | 0.32 | air |  |
| 29 | 71.89 | 8.51 | 1.497 / 81.61 | element 14 |
| 30 | -41.77 | 0.2 | air |  |
| 31 | 100.01 | 1.92 | 1.8061 / 33.27 | element 15 |
| 32 | 40.14 | 3.28 | air |  |
| 33 | 51.24 | 8.84 | 1.497 / 81.61 | element 16 |
| 34 | -82.7 | d34 | air |  |
| 35 | 84.59 | 5.52 | 1.497 / 81.61 | element 17 |
| 36 | -127.73 | 10.5 | air |  |
| 37 | infinity | 70 | 1.5168 / 64.2 |  |
| 38 | infinity | 5 | air |  |
| 39 | infinity | 3 | 1.4875 / 70.44 |  |
| 40 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23.71 | mm | 0.0948 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 64.17 | mm | 0.257 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 25.54 deg, position 1 | 11.35 | mm | 0.227 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 20.15 | mm | 0.0806 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 64.17 | mm | 0.257 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 29.33 deg, position 2 | 11.35 | mm | 0.227 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 17.14 | mm | 0.0686 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 64.17 | mm | 0.257 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 33.43 deg, position 3 | 11.35 | mm | 0.227 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, object
  distance.
- The spacings are for projection onto a screen 10260 mm from surface 1.
- **Doubtful values** `bf_1` (calculated 64.5915), `bf_2` (calculated 64.584), `bf_3` (calculated
  64.5807): the spacings give the printed 64.17 but the paraxial focus is at about 64.6 and the
  group focal lengths differ from the printed ones by up to 1.3%, so a printed prescription number
  is probably wrong.
- **Doubtful values** `ih_1` (no ray gets through), `ih_2` (no ray gets through), `ih_3` (no ray
  gets through): the calculator returns no chief ray with a finite screen (the zero-thickness
  surface 1 stops its solver); traced in small steps the ray lands at 11.22/11.17/11.15 for printed
  11.35 (distortion).
