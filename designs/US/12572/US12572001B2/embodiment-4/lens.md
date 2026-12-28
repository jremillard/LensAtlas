# Zoom lens, 12 elements, 16 to 29.17 mm, f/4.6 to 5.66

- lens: US12572001B2/embodiment-4
- source: US12572001B2
- example: Numerical Embodiment 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16 to 29.17
- f_number: 4.6 to 5.66
- half_field_deg: 48.58 to 36.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image capture apparatus having
the same". It has 12 elements and one aspheric surface. The focal length is 16 to 29.17 mm at f/4.6
to 5.66, with a half field of 48.58 to 36.57 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d12 | d17 | d19 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 16 | 4.6 | 48.58 | 22.55 | 4.71 | 2.26 | 5.43 | 7.84 | 13.04 |
| 2 | 20.22 | 4.97 | 45.05 | 12.93 | 4.81 | 2.44 | 4.78 | 7.24 | 19.2 |
| 3 | 29.17 | 5.66 | 36.57 | 1.2 | 4.91 | 3.69 | 3.15 | 4.07 | 30.42 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.925 | 1.8 | 2.0509 / 26.9 | element 1 |
| 2 | 21.334 | 4.87 | air |  |
| 3 | 79.995 | 1.4 | 1.95375 / 32.3 | element 2 |
| 4 | 24.034 | 4.47 | air |  |
| 5 | -91.221 | 1.3 | 1.497 / 81.5 | element 3 |
| 6 | 31.289 | 2 | air |  |
| 7 | 59.784 | 3.91 | 1.82097 / 22.5 | element 4 |
| 8 | -85.008 | d8 | air |  |
| 9 | 100 | 1 | 1.6398 / 34.5 | element 5 |
| 10 | 20 | 2.47 | 1.88645 / 38.8 | element 6 |
| 11 | -90.366 | 3 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 15.735 | 3.66 | 1.52647 / 69.8 | element 7 |
| 14 | -17.484 | 0.59 | air |  |
| 15 | -16.171 | 1 | 1.90043 / 37.4 | element 8 |
| 16 | 44.055 | 5.1 | 1.497 / 81.5 | element 9 |
| 17 | -13.352 | d17 | air |  |
| 18 | -14.286 | 1.1 | 1.87587 / 39.9 | element 10 |
| 19 | -74.875 | d19 | air |  |
| 20 | 5903.921 | 2.85 | 1.497 / 81.5 | element 11 |
| 21 | -33.757 | d21 | air | asphere |
| 22 | -98.558 | 3.58 | 1.804 / 46.5 | element 12 |
| 23 | -45 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 21 | 0 | 6.79219E-05 | 1.06797E-07 | 1.34694E-09 | -5.68552E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16 | mm | 0.064 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.04 | mm | 0.0522 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 48.58 deg, position 1 | 18.14 | mm | 0.363 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 20.22 | mm | 0.0809 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 19.2 | mm | 0.0768 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 45.05 deg, position 2 | 20.26 | mm | 0.405 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 29.17 | mm | 0.117 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 30.42 | mm | 0.122 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 36.57 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 15.7205), `ih_2` (calculated 19.0015): the printed height
  is that without distortion.
