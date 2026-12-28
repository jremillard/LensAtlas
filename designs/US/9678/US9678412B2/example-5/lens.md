# Zoom lens, 17 elements, 23.76 to 17.19 mm, f/2.5

- lens: US9678412B2/example-5
- source: US9678412B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 23.76 to 17.19
- f_number: 2.5
- half_field_deg: 25.54 to 33.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta, Inc. from the patent "Projection lens system having magnification
changing function and projector". It has 17 elements with spherical surfaces only. The focal length
is 23.76 to 17.19 mm at f/2.5, with a half field of 25.54 to 33.45 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 10240 from surface 1.
- Stop: surface 24.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d13 | d17 | d24 | d34 |
|---|---|---|---|---|---|---|---|---|
| 1 | 23.76 | 2.5 | 25.54 | 21.91 | 8.07 | 15.7 | 16.75 | 15.16 |
| 2 | 20.21 | 2.5 | 29.33 | 19.64 | 16.79 | 8.19 | 24.47 | 8.49 |
| 3 | 17.19 | 2.5 | 33.45 | 17.16 | 27.27 | 2.17 | 30.59 | 0.4 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 83.8 | 3.65 | 1.6584 / 50.85 | element 1 |
| 3 | 37.4 | 14.19 | air |  |
| 4 | 182.56 | 2.97 | 1.744 / 44.9 | element 2 |
| 5 | 49.19 | 24.26 | air |  |
| 6 | 237.44 | 10 | 1.5955 / 39.22 | element 3 |
| 7 | -64.86 | 6.57 | air |  |
| 8 | -2981.07 | 2.49 | 1.8052 / 25.46 | element 4 |
| 9 | 63.8 | d9 | air |  |
| 10 | -905.08 | 8.34 | 1.5168 / 64.2 | element 5 |
| 11 | -40.96 | 0.51 | air |  |
| 12 | -51.16 | 2.23 | 1.497 / 81.61 | element 6 |
| 13 | 73.9 | d13 | air |  |
| 14 | 156.01 | 6.74 | 1.5168 / 64.2 | element 7 |
| 15 | -79.08 | 14.14 | air |  |
| 16 | 45.22 | 5.56 | 1.6385 / 55.45 | element 8 |
| 17 | 365.67 | d17 | air |  |
| 18 | 645.48 | 1.55 | 1.4875 / 70.44 | element 9 |
| 19 | 27.15 | 9.09 | air |  |
| 20 | -64.94 | 1.64 | 1.4875 / 70.44 | element 10 |
| 21 | 934.06 | 4.64 | air |  |
| 22 | 53.01 | 3.31 | 1.7618 / 26.61 | element 11 |
| 23 | 227.23 | 17.16 | air |  |
| 24 | infinity | d24 | air | stop |
| 25 | -151.14 | 6.86 | 1.497 / 81.61 | element 12 |
| 26 | -30.07 | 2.57 | air |  |
| 27 | -27.25 | 1.61 | 1.8061 / 40.73 | element 13 |
| 28 | 196.43 | 1.15 | air |  |
| 29 | 73.67 | 7.9 | 1.4875 / 70.44 | element 14 |
| 30 | -41.87 | 5.02 | air |  |
| 31 | 102.13 | 1.91 | 1.834 / 37.35 | element 15 |
| 32 | 42.71 | 2.61 | air |  |
| 33 | 52.45 | 9.04 | 1.497 / 81.61 | element 16 |
| 34 | -73.01 | d34 | air |  |
| 35 | 70.02 | 5.62 | 1.497 / 81.61 | element 17 |
| 36 | -173.34 | 10.51 | air |  |
| 37 | infinity | 70 | 1.5168 / 64.2 |  |
| 38 | infinity | 5 | air |  |
| 39 | infinity | 3 | 1.4875 / 70.44 |  |
| 40 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23.76 | mm | 0.095 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 64.17 | mm | 0.257 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 25.54 deg, position 1 | 11.35 | mm | 0.227 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 20.21 | mm | 0.0808 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 64.17 | mm | 0.257 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 29.33 deg, position 2 | 11.35 | mm | 0.227 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 17.19 | mm | 0.0688 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 64.17 | mm | 0.257 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 33.45 deg, position 3 | 11.35 | mm | 0.227 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, object
  distance.
- The spacings are for projection onto a screen 10240 mm from surface 1.
- **Doubtful values** `ih_1` (no ray gets through), `ih_2` (no ray gets through), `ih_3` (no ray
  gets through): the calculator returns no chief ray with a finite screen (the zero-thickness
  surface 1 stops its solver); traced in small steps the ray lands at 11.19/11.18/11.17 for printed
  11.35 (distortion).
