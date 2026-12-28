# Zoom lens, 12 elements, 36.06 to 67.92 mm, f/4.84 to 5.77

- lens: US11966030B2/example-6
- source: US11966030B2
- example: Example 6, TABLE-US-00016 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.06 to 67.92
- f_number: 4.84 to 5.77
- half_field_deg: 39.4 to 21.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 12
elements and 2 aspheric surfaces. The focal length is 36.06 to 67.92 mm at f/4.84 to 5.77, with a
half field of 39.4 to 21.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d17 | d21 |
|---|---|---|---|---|---|---|
| 1 | 36.06 | 4.84 | 39.4 | 21.567 | 2.561 | 3.376 |
| 2 | 49.453 | 5.3 | 29.1 | 9.713 | 3.716 | 11.306 |
| 3 | 67.92 | 5.77 | 21.5 | 1.489 | 4.721 | 23.039 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.98959 | 1.85 | 1.74 / 28.3 | element 1 |
| 2 | 24.37501 | 3.848 | air |  |
| 3 | 54.94631 | 1 | 1.552 / 70.73 | element 2 |
| 4 | 20.66326 | 6.032 | air |  |
| 5 | -208.9287 | 1.01 | 1.51742 / 52.43 | element 3 |
| 6 | 21.63078 | 7.285 | 1.91082 / 35.25 | element 4 |
| 7 | 268.18627 | 2.943 | air |  |
| 8 | -61.85589 | 1.039 | 1.48749 / 70.42 | element 5 |
| 9 | -205.40726 | d9 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 16.30809 | 5.105 | 1.497 / 81.59 | element 6 |
| 12 | -37.42224 | 0.1 | air |  |
| 13 | -54.52659 | 1.25 | 1.58313 / 59.38 | element 7, asphere |
| 14 | -204.8714 | 4.643 | air | asphere |
| 15 | -255.75168 | 1 | 1.744 / 44.79 | element 8 |
| 16 | 17.51443 | 6.989 | 1.47329 / 78.16 | element 9 |
| 17 | -17.66529 | d17 | air |  |
| 18 | 235.18307 | 3.75 | 1.48749 / 70.44 | element 10 |
| 19 | 26.85953 | 10.841 | air |  |
| 20 | -18.1075 | 1.5 | 1.74 / 28.3 | element 11 |
| 21 | -39.64836 | d21 | air |  |
| 22 | 92.47888 | 11.342 | 1.84666 / 23.78 | element 12 |
| 23 | -194.68781 | 12.645 | air |  |
| 24 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 25 | infinity | 1.123 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 13 | 0 | 1.0426306E-04 | -2.5911222E-06 | -1.3693691E-07 | 7.2961792E-08 | -2.0983661E-08 | 1.3814194E-09 | -2.1618987E-11 |
| 14 | 0 | 1.7318619E-04 | -4.3440832E-06 | 7.6826995E-07 | -9.2639546E-08 | 2.535379E-09 | -3.5684015E-10 | 2.62144E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.06 | mm | 0.144 | printed | TABLE-US-00016 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 15.647 | mm | 0.0626 | printed | TABLE-US-00016 or the text next to it |
| f_2 | focal length | position 2 | 49.453 | mm | 0.198 | printed | TABLE-US-00016 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 15.647 | mm | 0.0626 | printed | TABLE-US-00016 or the text next to it |
| f_3 | focal length | position 3 | 67.92 | mm | 0.272 | printed | TABLE-US-00016 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 15.647 | mm | 0.0626 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
