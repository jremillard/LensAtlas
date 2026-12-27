# Zoom lens, 17 elements, 4.25 to 213.01 mm, f/1.65 to 6.5

- lens: US9715090B2/embodiment-5
- source: US9715090B2
- example: Numerical Embodiment 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.25 to 213.01
- f_number: 1.65 to 6.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 17 elements and 3 aspheric surfaces. The focal length is 4.25 to 213.01
mm at f/1.65 to 6.5. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d15 | d22 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 4.25 | 1.65 | not given | 0.55 | 35.09 | 7.59 | 4.32 |
| 2 | 71.59 | 5.95 | not given | 30.02 | 5.62 | 1.81 | 10.1 |
| 3 | 213.01 | 6.5 | not given | 34.04 | 1.6 | 11.31 | 0.6 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.337 | 1.3 | 2.00069 / 25.5 | element 1 |
| 2 | 35.864 | 7.13 | 1.43875 / 94.9 | element 2 |
| 3 | -2962.152 | 0.1 | air |  |
| 4 | 38.914 | 3 | 1.497 / 81.5 | element 3 |
| 5 | 81.708 | 0.1 | air |  |
| 6 | 31.764 | 3.49 | 1.49741 / 81.5 | element 4 |
| 7 | 82.659 | d7 | air |  |
| 8 | 74.736 | 0.45 | 2.001 / 29.1 | element 5 |
| 9 | 6.188 | 3 | air |  |
| 10 | -26.341 | 1.52 | 1.95906 / 17.5 | element 6 |
| 11 | -10.361 | 0.4 | 2.001 / 29.1 | element 7 |
| 12 | 27.305 | 0.1 | air |  |
| 13 | 15.129 | 2.29 | 1.95906 / 17.5 | element 8 |
| 14 | -23.933 | 0.4 | 2.001 / 29.1 | element 9 |
| 15 | 99.734 | d15 | air |  |
| 16 | infinity | 1.5 | air | stop |
| 17 | 28.642 | 2.05 | 1.76802 / 49.2 | element 10, asphere |
| 18 | -146.61 | 0.1 | air | asphere |
| 19 | 35.035 | 3.18 | 1.43875 / 94.9 | element 11 |
| 20 | -32.705 | 0.1 | air |  |
| 21 | 83.358 | 0.6 | 2.001 / 28.5 | element 12 |
| 22 | 34.579 | d22 | air |  |
| 23 | 27.633 | 2.31 | 1.55332 / 71.7 | element 13, asphere |
| 24 | -35.86 | 0.1 | air |  |
| 25 | 19.785 | 0.5 | 1.95906 / 17.5 | element 14 |
| 26 | 13.686 | 2.87 | 1.43875 / 94.9 | element 15 |
| 27 | -35.518 | d27 | air |  |
| 28 | -28.785 | 0.5 | 1.97454 / 31.7 | element 16 |
| 29 | 8.686 | 3.03 | air |  |
| 30 | 37.804 | 1.5 | 1.77271 / 25.4 | element 17 |
| 31 | -12.366 | 0.5 | air |  |
| 32 | infinity | 2.2 | 1.516 / 64.2 |  |
| 33 | infinity | 3.89 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | 0 | -3.07742E-05 | 3.73797E-08 | -9.05237E-10 | 3.99687E-12 |
| 18 | 0 | 1.08386E-05 | 2.62614E-08 | 0 | 0 |
| 23 | 0 | -4.39913E-05 | -2.61254E-07 | 1.43198E-08 | -1.35657E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.25 | mm | 0.017 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.84 | mm | 0.0234 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 71.59 | mm | 0.286 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.84 | mm | 0.0358 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 213.01 | mm | 0.852 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.84 | mm | 0.107 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf_3`
  (calculated 5.68928). The patent means something else, or the number was misread.
