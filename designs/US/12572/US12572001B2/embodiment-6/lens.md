# Zoom lens, 12 elements, 15.6 to 29.15 mm, f/4.54 to 5.73

- lens: US12572001B2/embodiment-6
- source: US12572001B2
- example: Numerical Embodiment 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.6 to 29.15
- f_number: 4.54 to 5.73
- half_field_deg: 49.09 to 35.72
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image capture apparatus having
the same". It has 12 elements and 2 aspheric surfaces. The focal length is 15.6 to 29.15 mm at
f/4.54 to 5.73, with a half field of 49.09 to 35.72 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d17 | d19 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 15.6 | 4.54 | 49.09 | 30.79 | 2.82 | 10.38 | 18.33 |
| 2 | 19 | 4.86 | 44.98 | 19.62 | 2.53 | 8.6 | 24.39 |
| 3 | 29.15 | 5.73 | 35.72 | 1.2 | 3.93 | 7.1 | 34.47 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.382 | 1.8 | 2.0509 / 26.9 | element 1 |
| 2 | 19.375 | 6.91 | air |  |
| 3 | 148.313 | 1.4 | 1.95375 / 32.3 | element 2 |
| 4 | 28.489 | 5.81 | air |  |
| 5 | -43.395 | 1.3 | 1.497 / 81.5 | element 3 |
| 6 | 35.729 | 0.2 | air |  |
| 7 | 35.165 | 8.11 | 1.79522 / 32 | element 4 |
| 8 | -51.64 | d8 | air |  |
| 9 | 100 | 1 | 1.51753 / 52.4 | element 5 |
| 10 | 20 | 2.47 | 1.82588 / 45 | element 6 |
| 11 | -7234.968 | 3.06 | air |  |
| 12 | infinity | 7.94 | air | stop |
| 13 | 20.503 | 3.02 | 1.56724 / 64.1 | element 7 |
| 14 | -21.985 | 0.74 | air |  |
| 15 | -16.908 | 1 | 1.90043 / 37.4 | element 8 |
| 16 | 58.603 | 4.42 | 1.497 / 81.5 | element 9 |
| 17 | -15.011 | d17 | air |  |
| 18 | -23.876 | 1.1 | 1.85 / 35 | element 10 |
| 19 | -82.849 | d19 | air |  |
| 20 | 112.899 | 3.87 | 1.49967 / 65.6 | element 11, asphere |
| 21 | -32.833 | 2.02 | air | asphere |
| 22 | -40.113 | 1.5 | 1.75377 / 52.3 | element 12 |
| 23 | -87.118 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 20 | 0 | 8.69555E-06 | -1.43147E-07 | 1.23812E-09 | -8.16964E-12 |
| 21 | 0 | 4.80363E-05 | -4.52567E-08 | 1.32395E-09 | -7.4026E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.6 | mm | 0.0624 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 18.33 | mm | 0.0733 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 49.09 deg, position 1 | 18 | mm | 0.36 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 19 | mm | 0.076 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 24.39 | mm | 0.0976 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 44.98 deg, position 2 | 18.99 | mm | 0.38 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 29.15 | mm | 0.117 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 34.47 | mm | 0.138 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 35.72 deg, position 3 | 20.96 | mm | 0.419 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 15.4351), `ih_2` (calculated 17.0073), `ih_3` (calculated
  20.3372): the printed height is that without distortion.
