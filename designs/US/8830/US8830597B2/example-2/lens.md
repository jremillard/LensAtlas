# Zoom lens, 13 elements, 2.55 to 75.18 mm, f/1.85 to 3.5

- lens: US8830597B2/example-2
- source: US8830597B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.55 to 75.18
- f_number: 1.85 to 3.5
- half_field_deg: 36.88 to 1.71
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 13 elements and 4 aspheric surfaces. The focal length is 2.55 to 75.18
mm at f/1.85 to 3.5, with a half field of 36.88 to 1.71 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 2.55 | 1.85 | 36.88 | 0.3 | 25.22 | 6.85 | 0.97 | 7.05 |
| 2 | 21.11 | 3.07 | 6.09 | 18.76 | 6.75 | 0.95 | 6.51 | 7.41 |
| 3 | 75.18 | 3.5 | 1.71 | 25.25 | 0.26 | 0.27 | 6.57 | 8.03 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.787 | 1.2 | 1.85478 / 24.8 | element 1 |
| 2 | 24.448 | 4 | 1.59522 / 67.7 | element 2 |
| 3 | -5084.796 | 0.15 | air |  |
| 4 | 28.688 | 2.5 | 1.804 / 46.6 | element 3 |
| 5 | 127.204 | d5 | air |  |
| 6 | -1293.624 | 0.8 | 1.883 / 40.8 | element 4 |
| 7 | 6.262 | 1.9 | air |  |
| 8 | 118.048 | 0.6 | 1.83481 / 42.7 | element 5 |
| 9 | 11.281 | 1.2 | air |  |
| 10 | -17.887 | 0.6 | 1.804 / 46.6 | element 6 |
| 11 | 128.375 | 0.3 | air |  |
| 12 | 16.494 | 2 | 1.95906 / 17.5 | element 7 |
| 13 | -153.819 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 9.963 | 2.8 | 1.55332 / 71.7 | element 8, asphere |
| 16 | -21.228 | 2.6 | air | asphere |
| 17 | 15.014 | 0.6 | 2.001 / 29.1 | element 9 |
| 18 | 7.609 | 0.5 | air |  |
| 19 | 8.956 | 2.5 | 1.43875 / 94.9 | element 10 |
| 20 | -10 | d20 | air |  |
| 21 | -2344.892 | 0.6 | 1.55332 / 71.7 | element 11, asphere |
| 22 | 6.609 | d22 | air | asphere |
| 23 | 8.056 | 2.73 | 1.59522 / 67.7 | element 12 |
| 24 | -9.731 | 0.65 | 1.84666 / 23.8 | element 13 |
| 25 | -17.795 | 1.87 | air |  |
| 26 | infinity | 1.78 | 1.544 / 60 |  |
| 27 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 15 | -0.329101 | -9.89697E-05 | 7.19183E-07 | -1.87197E-08 | 3.15287E-10 | -4.65304E-11 |
| 16 | -10.6201 | 1.37361E-04 | 3.10899E-07 | 3.75177E-09 | -6.14276E-11 | -6.89459E-11 |
| 21 | 649081 | -4.03975E-05 | 2.52915E-05 | -1.04384E-06 | -1.60646E-07 | 0 |
| 22 | -0.397997 | 1.04662E-04 | 1.91884E-05 | -1.34853E-06 | 5.06561E-07 | -8.45556E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.55 | mm | 0.0102 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.23 | mm | 0.0169 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.88 deg, position 1 | 1.91 | mm | 0.0382 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 21.11 | mm | 0.0844 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.23 | mm | 0.0169 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.09 deg, position 2 | 2.25 | mm | 0.045 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 75.18 | mm | 0.301 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.23 | mm | 0.0376 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.71 deg, position 3 | 2.25 | mm | 0.045 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 1.68646): the printed height is that without distortion.
