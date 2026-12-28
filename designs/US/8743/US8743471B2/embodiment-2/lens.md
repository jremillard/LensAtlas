# Zoom lens, 9 elements, 14.49 to 40.53 mm, f/3.64 to 5.82

- lens: US8743471B2/embodiment-2
- source: US8743471B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.49 to 40.53
- f_number: 3.64 to 5.82
- half_field_deg: 40.62 to 14.79
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 9 elements and 10 aspheric surfaces. The focal length is 14.49
to 40.53 mm at f/3.64 to 5.82, with a half field of 40.62 to 14.79 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 14.4902 | 3.64036 | 40.6173 | 15.8506 | 1.6 | 6.3496 | 14.198938 |
| 2 | 24.2342 | 5.30465 | 24.4637 | 6.4043 | 5.8476 | 7.7741 | 14.198319 |
| 3 | 40.53 | 5.82411 | 14.7891 | 0.6 | 12.8283 | 9.2548 | 14.196598 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.9706 | 0.8 | 1.88202 / 37.2 | element 1, asphere |
| 2 | 10.3498 | 5.4388 | air | asphere |
| 3 | -14.5889 | 0.5 | 1.59282 / 68.6 | element 2 |
| 4 | -1000 | 0.2 | air |  |
| 5 | 19.2722 | 1.0438 | 2.10205 / 16.8 | element 3, asphere |
| 6 | 28.8604 | d6 | air | asphere |
| 7 | 12.3348 | 2.0067 | 1.772 / 50 | element 4, asphere |
| 8 | -204.7911 | 1 | air | asphere |
| 9 | infinity | 2 | air | stop |
| 10 | 22.8152 | 0.4 | 1.90366 / 31.3 | element 5 |
| 11 | 7.4693 | 3.4229 | 1.497 / 81.6 | element 6 |
| 12 | -21.6508 | 1.642 | air |  |
| 13 | 41.2319 | 1.2 | 1.56732 / 42.8 | element 7 |
| 14 | -628.0081 | d14 | air |  |
| 15 | -1000 | 0.4 | 1.772 / 50 | element 8, asphere |
| 16 | 11.6087 | d16 | air | asphere |
| 17 | 49.4908 | 3.2154 | 1.772 / 50 | element 9, asphere |
| 18 | -48.6027 | d18 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 0 | 4.49146E-06 | -5.78548E-08 | 3.29283E-10 |
| 2 | 0 | -4.40117E-05 | 5.55705E-06 | -2.86645E-08 | 1.41009E-10 |
| 5 | 0 | -1E-04 | -1.84082E-06 | 7.28946E-08 | -1.92707E-09 |
| 6 | 0 | -7.07949E-05 | -1.9396E-06 | 5.86689E-08 | -1.61052E-09 |
| 7 | 0 | -3.58808E-05 | 7.28129E-07 | -4.8433E-08 | 5.9657E-10 |
| 8 | 0 | 6.28061E-05 | 4.75342E-07 | -4.77253E-08 | 6.26358E-10 |
| 15 | 0 | 0 | 1.09067E-05 | -9.35642E-07 | 2.15638E-08 |
| 16 | 0 | 1.59365E-05 | 1.08746E-05 | -9.68109E-07 | 2.12985E-08 |
| 17 | 0 | -3.90197E-06 | 5.69879E-07 | -2.60874E-09 | -3.41674E-11 |
| 18 | 0 | -2.34267E-05 | 2.11276E-07 | 3.97936E-09 | -6.65429E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.4902 | mm | 0.058 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.199 | mm | 0.0568 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.6173 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 24.2342 | mm | 0.0969 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.199 | mm | 0.0568 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 40.53 | mm | 0.162 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.199 | mm | 0.0568 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
