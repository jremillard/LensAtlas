# Zoom lens, 9 elements, 9.27 to 17.7 mm, f/4.11 to 5.76

- lens: US10042144B2/embodiment-4
- source: US10042144B2
- example: Numerical Embodiment 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.27 to 17.7
- f_number: 4.11 to 5.76
- half_field_deg: 55.72 to 37.53
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Image pickup apparatus". It has 9 elements
and 4 aspheric surfaces. The focal length is 9.27 to 17.7 mm at f/4.11 to 5.76, with a half field of
55.72 to 37.53 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 9.27 | 4.11 | 55.72 | 13.04 | 2.25 | 5.66 | 7.57 |
| 2 | 13.52 | 4.94 | 45.16 | 4.94 | 2.55 | 4.98 | 12.01 |
| 3 | 17.7 | 5.76 | 37.53 | 0.8 | 2.85 | 4.12 | 16.62 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.993 | 1.5 | 1.58313 / 59.4 | element 1 |
| 2 | 10.13 | 8.52 | air | asphere |
| 3 | 75.017 | 1.5 | 1.6968 / 55.5 | element 2 |
| 4 | 11.612 | 3.53 | air |  |
| 5 | 14.259 | 2.1 | 2.00069 / 25.5 | element 3 |
| 6 | 21.828 | d6 | air |  |
| 7 | 14.812 | 1.8 | 1.85135 / 40.1 | element 4, asphere |
| 8 | -74.045 | 0.8 | 1.80809 / 22.8 | element 5 |
| 9 | 18.318 | 1.19 | air |  |
| 10 | 30.969 | 1.8 | 1.55332 / 71.7 | element 6 |
| 11 | -23.879 | 1.05 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | -17.411 | 0.75 | 1.55332 / 71.7 | element 7 |
| 14 | -11.449 | d14 | air | asphere |
| 15 | 58.46 | 2.75 | 1.497 / 81.5 | element 8 |
| 16 | -12.409 | 0.92 | air |  |
| 17 | -12.93 | 1.05 | 1.85135 / 40.1 | element 9, asphere |
| 18 | -112.172 | d18 | air |  |
| 19 | infinity | 1.2 | 1.51633 / 64.1 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 22 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.388288 | 4.21397E-06 | 1.8588E-07 | -1.3995E-09 | 1.16682E-11 |
| 7 | 0 | -9.92045E-05 | 8.97045E-07 | -1.17947E-07 | 2.90064E-09 |
| 14 | 0 | 4.67652E-05 | 1.12889E-07 | 0 | 0 |
| 17 | -1.40851 | -1.99054E-04 | -8.02251E-07 | 3.30134E-09 | -2.72115E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.27 | mm | 0.0371 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 9.69 | mm | 0.0388 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 55.72 deg, position 1 | 13.6 | mm | 0.272 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 13.52 | mm | 0.0541 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 14.13 | mm | 0.0565 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 45.16 deg, position 2 | 13.6 | mm | 0.272 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 17.7 | mm | 0.0708 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 18.74 | mm | 0.075 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 37.53 deg, position 3 | 13.6 | mm | 0.272 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 11.701), `ih_2` (calculated 13.077): the printed height is
  that without distortion.
