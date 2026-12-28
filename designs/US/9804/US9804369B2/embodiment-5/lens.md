# Zoom lens, 14 elements, 4.85 to 116.09 mm, f/1.65 to 4

- lens: US9804369B2/embodiment-5
- source: US9804369B2
- example: Numerical Embodiment 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.85 to 116.09
- f_number: 1.65 to 4
- half_field_deg: 33.81 to 1.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and imaging apparatus including the
same". It has 14 elements and 4 aspheric surfaces. The focal length is 4.85 to 116.09 mm at f/1.65
to 4, with a half field of 33.81 to 1.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d14 | d20 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 4.85 | 1.65 | 33.81 | 0.6 | 27.19 | 10.82 | 7.73 |
| 2 | 39.12 | 3.49 | 4.75 | 21.55 | 6.24 | 3.77 | 14.78 |
| 3 | 116.09 | 4 | 1.6 | 26.79 | 1 | 16.55 | 2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.799 | 1.25 | 1.84666 / 23.8 | element 1 |
| 2 | 34.251 | 5.31 | 1.497 / 81.5 | element 2 |
| 3 | 279.634 | 0.15 | air |  |
| 4 | 36.185 | 3.55 | 1.497 / 81.5 | element 3 |
| 5 | 139.79 | 0.1 | air |  |
| 6 | 29.719 | 2.8 | 1.6968 / 55.5 | element 4 |
| 7 | 64.004 | d7 | air |  |
| 8 | 45.698 | 0.6 | 2.001 / 29.1 | element 5 |
| 9 | 5.822 | 3.65 | air |  |
| 10 | -48.405 | 0.6 | 1.76802 / 49.2 | element 6, asphere |
| 11 | 35.061 | 0.12 | air | asphere |
| 12 | 43.892 | 0.5 | 1.91082 / 35.3 | element 7 |
| 13 | 11.45 | 2.17 | 1.95906 / 17.5 | element 8 |
| 14 | -132.546 | d14 | air |  |
| 15 | infinity | 1 | air | stop |
| 16 | 10.559 | 4.17 | 1.6935 / 53.2 | element 9, asphere |
| 17 | -40.951 | 0.18 | air | asphere |
| 18 | 18.894 | 0.91 | 1.60311 / 60.6 | element 10 |
| 19 | 25.147 | 0.6 | 2.001 / 29.1 | element 11 |
| 20 | 9.225 | d20 | air |  |
| 21 | 19.776 | 3.57 | 1.60311 / 60.6 | element 12 |
| 22 | -10.881 | 0.6 | 2.00069 / 25.5 | element 13 |
| 23 | -22.189 | 0.15 | air |  |
| 24 | -118.535 | 1.28 | 1.51633 / 64.1 | element 14 |
| 25 | -24.533 | d25 | air |  |
| 26 | infinity | 1.5 | 1.515 / 70 |  |
| 27 | infinity | 3.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 91.3879 | -1.22707E-03 | 3.20881E-05 | -3.80905E-07 | -1.69004E-08 |
| 11 | -23.2309 | -1.4206E-03 | 3.44555E-05 | -7.89692E-07 | -5.23523E-09 |
| 16 | -0.43869 | -4.08007E-05 | 7.92561E-08 | 4.38561E-09 | -7.57322E-11 |
| 17 | 12.3404 | 9.72088E-05 | 1.63501E-07 | -2.03402E-09 | -1.33408E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.85 | mm | 0.0194 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 12.52 | mm | 0.0501 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.81 deg, position 1 | 3.25 | mm | 0.065 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 39.12 | mm | 0.156 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 19.57 | mm | 0.0783 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 4.75 deg, position 2 | 3.25 | mm | 0.065 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 116.09 | mm | 0.464 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.79 | mm | 0.058 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.6 deg, position 3 | 3.25 | mm | 0.065 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 3.08985): the printed height is that without distortion.
