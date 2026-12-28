# Zoom lens, 10 elements, 5.272 to 12.369 mm, f/2.07 to 2.9

- lens: US8446520B2/embodiment-6
- source: US8446520B2
- example: Embodiment 6, TABLE-US-00017 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.272 to 12.369
- f_number: 2.07 to 2.9
- half_field_deg: 45.57 to 21.14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 10 elements and 4 aspheric surfaces. The focal length is 5.272 to 12.369 mm at f/2.07 to 2.9,
with a half field of 45.57 to 21.14 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.2722 | 2.07113 | 45.5746 | 20.6299 | 4.5627 | 4.371 | 3.9394 | 0.888911 |
| 2 | 8.0461 | 2.41942 | 31.5348 | 9.0961 | 4.1342 | 6.0841 | 5.2238 | 0.882933 |
| 3 | 12.3686 | 2.90424 | 21.1424 | 1.5 | 3 | 8.1675 | 7.7877 | 0.868175 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 180 | 2.289 | 1.68966 / 53 | element 1 |
| 2 | 7.288 | 4.711 | air | asphere |
| 3 | 14.171 | 2.2 | 1.92286 / 20.9 | element 2 |
| 4 | 19.491 | d4 | air |  |
| 5 | 10.518 | 1.927 | 1.80359 / 40.8 | element 3, asphere |
| 6 | -51.34 | 0.005 | 1.56732 / 42.8 | element 4 |
| 7 | -51.34 | 0.5 | 1.8061 / 33.3 | element 5 |
| 8 | 13.356 | d8 | air |  |
| 9 | infinity | 0.3 | air | stop |
| 10 | 10.525 | 2.65 | 1.68863 / 52.8 | element 6, asphere |
| 11 | -54.919 | 0.419 | air |  |
| 12 | 12.872 | 1.531 | 1.83481 / 42.7 | element 7 |
| 13 | -15.87 | 0.005 | 1.56732 / 42.8 | element 8 |
| 14 | -15.87 | 0.4 | 1.72825 / 28.3 | element 9 |
| 15 | 6.376 | d15 | air |  |
| 16 | 12.874 | 2.4 | 1.60602 / 57.4 | element 10 |
| 17 | 97.674 | d17 | air | asphere |
| 18 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -2.3511 | 5.39797E-04 | -4.24274E-06 | 4.317E-08 | -2.06007E-10 | 0 |
| 5 | 2.25128 | -2.69414E-04 | -8.36928E-06 | 1.70475E-07 | -1.06907E-08 | 0 |
| 10 | -0.0679889 | -2.35469E-04 | 7.04263E-06 | -6.68534E-07 | 2.0097E-08 | 0 |
| 17 | 0 | 4.92082E-05 | 1.12407E-05 | -1.40025E-06 | 7.3826E-08 | -1.4695E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.2722 | mm | 0.0211 | printed | TABLE-US-00017 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.8889 | mm | 0.006 | printed | TABLE-US-00017 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.5746 deg, position 1 | 4.625 | mm | 0.0925 | printed | TABLE-US-00017 or the text next to it |
| f_2 | focal length | position 2 | 8.0461 | mm | 0.0322 | printed | TABLE-US-00017 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.88292 | mm | 0.006 | printed | TABLE-US-00017 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 31.5348 deg, position 2 | 4.625 | mm | 0.0925 | printed | TABLE-US-00017 or the text next to it |
| f_3 | focal length | position 3 | 12.3686 | mm | 0.0495 | printed | TABLE-US-00017 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.86816 | mm | 0.00618 | printed | TABLE-US-00017 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 21.1424 deg, position 3 | 4.625 | mm | 0.0925 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
