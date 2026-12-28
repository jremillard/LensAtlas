# Zoom lens, 13 elements, 4.93 to 127.97 mm, f/2.41 to 5.66

- lens: US7880975B2/embodiment-5
- source: US7880975B2
- example: Numerical Embodiment 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.93 to 127.97
- f_number: 2.41 to 5.66
- half_field_deg: 37.87 to 1.71
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and imaging device having same". It
has 13 elements and 6 aspheric surfaces. The focal length is 4.93 to 127.97 mm at f/2.41 to 5.66,
with a half field of 37.87 to 1.71 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d13 | d18 | d21 | d24 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.93 | 2.41 | 37.87 | 0.95 | 20.72 | 10.36 | 5.02 | 6 | 2 |
| 2 | 11.57 | 2.85 | 18.32 | 11.36 | 11 | 6.94 | 8.51 | 8.57 | 2.1 |
| 3 | 127.97 | 5.66 | 1.71 | 28.96 | 0.71 | 1.14 | 25.28 | 0.54 | 0.18 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.175 | 1.7 | 1.84666 / 23.9 | element 1 |
| 2 | 36.572 | 5.75 | 1.43875 / 95 | element 2 |
| 3 | -478.949 | 0.1 | air |  |
| 4 | 30 | 4.98 | 1.618 / 63.3 | element 3, asphere |
| 5 | 252.025 | d5 | air |  |
| 6 | -90.229 | 1 | 2.0033 / 28.3 | element 4, asphere |
| 7 | 9.357 | 3.48 | air | asphere |
| 8 | -19.074 | 0.9 | 1.62041 / 60.3 | element 5 |
| 9 | 13.515 | 0 | air |  |
| 10 | 13.515 | 1.94 | 1.92286 / 18.9 | element 6 |
| 11 | -131.736 | 0 | air |  |
| 12 | infinity | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 7.241 | 3.57 | 1.801 / 35 | element 7, asphere |
| 15 | 209.387 | 0.7 | air |  |
| 16 | 48.547 | 0.6 | 2.0033 / 28.3 | element 8, asphere |
| 17 | 4.621 | 2.96 | 1.497 / 81.5 | element 9 |
| 18 | infinity | d18 | air |  |
| 19 | 22.015 | 3.12 | 1.83481 / 42.7 | element 10, asphere |
| 20 | -13.113 | 0.5 | 1.84666 / 23.9 | element 11 |
| 21 | -50.136 | d21 | air |  |
| 22 | 128.008 | 1 | 1.84666 / 23.9 | element 12 |
| 23 | -39.986 | 0.5 | 1.83481 / 42.7 | element 13 |
| 24 | -761.335 | d24 | air |  |
| 25 | infinity | 0.75 | 1.51633 / 64.1 |  |
| 26 | infinity | 0.14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.286945 | 4.16214E-07 | 2.67932E-10 | -7.20494E-13 | 2.60443E-15 |
| 6 | 109.096 | -9.84834E-05 | 8.25521E-06 | -1.31249E-07 | 7.68951E-10 |
| 7 | 0.855721 | -3.42147E-04 | 4.4743E-06 | 2.1801E-07 | -7.31836E-09 |
| 14 | -1.18516 | 2.92303E-04 | 2.55547E-06 | 8.04274E-09 | -1.67373E-09 |
| 16 | -309.369 | 2.17223E-04 | -1.50751E-05 | 5.72254E-07 | -1.43491E-09 |
| 19 | 1.14824 | 4.01887E-06 | -9.3842E-07 | 3.92096E-08 | -4.61768E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.93 | mm | 0.0197 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 2.63 | mm | 0.0105 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.87 deg, position 1 | 3.83 | mm | 0.0766 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 11.57 | mm | 0.0463 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 2.73 | mm | 0.0109 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 18.32 deg, position 2 | 3.83 | mm | 0.0766 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 127.97 | mm | 0.512 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 0.81 | mm | 0.064 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.71 deg, position 3 | 3.83 | mm | 0.0766 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 3.49939): the printed height is that without distortion.
- **Doubtful value** `bf_2` (calculated 2.74601): BF 2.73 vs 2.746 calculated; rounding of the
  two-decimal zoom spaces.
- **Doubtful value** `bf_3` (calculated 0.907266): tele BF 0.81 vs 0.907 (f 127.48 vs 127.97)
  because the system is very sensitive to the rounded d5=28.96 (+0.01 mm gives f=127.97, BF 0.83);
  lens file matches the table.
