# Zoom lens, 11 elements, 4.82 to 110.69 mm, f/1.65 to 3.5

- lens: US9804369B2/embodiment-7
- source: US9804369B2
- example: Numerical Embodiment 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.82 to 110.69
- f_number: 1.65 to 3.5
- half_field_deg: 34 to 1.68
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and imaging apparatus including the
same". It has 11 elements and 4 aspheric surfaces. The focal length is 4.82 to 110.69 mm at f/1.65
to 3.5, with a half field of 34 to 1.68 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d13 | d18 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 4.82 | 1.65 | 34 | 0.6 | 28.93 | 9.91 | 7.12 |
| 2 | 40.34 | 3.17 | 4.61 | 23.36 | 6.17 | 3.63 | 13.39 |
| 3 | 110.69 | 3.5 | 1.68 | 28.35 | 1.17 | 14.98 | 2.05 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.667 | 1.25 | 1.85478 / 24.8 | element 1 |
| 2 | 34.815 | 5.8 | 1.497 / 81.5 | element 2 |
| 3 | 363.768 | 0.15 | air |  |
| 4 | 36.159 | 3.77 | 1.497 / 81.5 | element 3 |
| 5 | 119.284 | 0.1 | air |  |
| 6 | 32.168 | 2.75 | 1.6968 / 55.5 | element 4 |
| 7 | 71.57 | d7 | air |  |
| 8 | 49.221 | 0.5 | 1.95375 / 32.3 | element 5 |
| 9 | 6.23 | 3.81 | air |  |
| 10 | -15.054 | 0.45 | 1.85135 / 40.1 | element 6, asphere |
| 11 | 26.942 | 0.53 | air | asphere |
| 12 | 24.97 | 1.76 | 1.95906 / 17.5 | element 7 |
| 13 | -31.085 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 10.145 | 4.59 | 1.58313 / 59.5 | element 8, asphere |
| 16 | -28.39 | 1.81 | air | asphere |
| 17 | 19.093 | 0.5 | 2.00069 / 25.5 | element 9 |
| 18 | 9.428 | d18 | air |  |
| 19 | 16.746 | 3.9 | 1.60311 / 60.6 | element 10 |
| 20 | -10.021 | 0.5 | 2.00069 / 25.5 | element 11 |
| 21 | -17.101 | d21 | air |  |
| 22 | infinity | 1.5 | 1.515 / 70 |  |
| 23 | infinity | 3.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 |
|---|---|---|---|---|---|---|---|
| 10 | 1.636 | 0 | -5.81393E-05 | 0 | -6.42552E-08 | 0 | -7.21516E-08 |
| 11 | -24.3612 | 0 | -6.17765E-05 | 0 | -2.06892E-06 | 0 | -1.18192E-09 |
| 15 | -1.05765 | 1.14761E-05 | 0 | 3.804E-06 | 0 | 7.82312E-09 | 0 |
| 16 | -14.28 | 6.34898E-06 | 0 | 4.89347E-06 | 0 | -2.17641E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.82 | mm | 0.0193 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 11.91 | mm | 0.0476 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.0 deg, position 1 | 3.25 | mm | 0.065 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 40.34 | mm | 0.161 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 18.18 | mm | 0.0727 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 4.61 deg, position 2 | 3.25 | mm | 0.065 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 110.69 | mm | 0.443 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.84 | mm | 0.0553 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.68 deg, position 3 | 3.25 | mm | 0.065 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 3.08566): the printed height is that without distortion.
