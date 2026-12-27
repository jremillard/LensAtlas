# Zoom lens, 12 elements, 4.197 to 23.904 mm, f/1.65 to 3.43

- lens: US10114201B2/example-2
- source: US10114201B2
- example: Practical Example 2, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.197 to 23.904
- f_number: 1.65 to 3.43
- half_field_deg: 31.06
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Intellectual Property Management Co., Ltd. from the patent "Zoom lens
system, image capturing device". It has 12 elements and 7 aspheric surfaces. The focal length is
4.197 to 23.904 mm at f/1.65 to 3.43, with a half field of 31.06 degrees. The table gives 3
positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d18 | d20 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 4.1966 | 1.64659 | 31.0602 | 34.1496 | 1.6271 | 2.49 | 5.403567 |
| 2 | 10.2824 | 2.36958 | 31.0602 | 9.8044 | 6.0477 | 5.9849 | 5.403473 |
| 3 | 23.9042 | 3.42633 | 31.0602 | 0.4 | 12.7331 | 14.3676 | 5.403684 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.2231 | 1.4 | 1.7725 / 49.6 | element 1 |
| 2 | 12.9078 | 7.0761 | air |  |
| 3 | -168.801 | 1 | 1.80755 / 40.9 | element 2 |
| 4 | 16.376 | 1.1703 | air | asphere |
| 5 | 29.0282 | 0.85 | 1.48749 / 70.4 | element 3 |
| 6 | 17.5367 | 4.2916 | 1.92286 / 20.9 | element 4 |
| 7 | 1850.9574 | 2.3365 | air |  |
| 8 | -20.6826 | 0.75 | 1.7725 / 49.6 | element 5 |
| 9 | -56.759 | d9 | air |  |
| 10 | 15.7926 | 4.4562 | 1.55352 / 71.4 | element 6, asphere |
| 11 | -36.0997 | 1.6402 | air | asphere |
| 12 | infinity | 1.5577 | air | stop |
| 13 | 46.9546 | 0.7 | 1.834 / 37.3 | element 7 |
| 14 | 13.5148 | 5.8445 | 1.497 / 81.6 | element 8 |
| 15 | -15.7205 | 0.2 | air |  |
| 16 | 18.5903 | 3.7624 | 1.59282 / 68.6 | element 9 |
| 17 | -21.5776 | 0.6 | 1.834 / 37.3 | element 10 |
| 18 | 84.9791 | d18 | air |  |
| 19 | 58.5672 | 0.7 | 1.684 / 31.3 | element 11, asphere |
| 20 | 7.586 | d20 | air | asphere |
| 21 | 22.186 | 3.5427 | 1.81607 / 24.1 | element 12, asphere |
| 22 | -27.994 | d22 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | -0.0112535 | -3.93251E-05 | 5.25752E-08 | -2.13464E-09 | 1.69349E-11 | -6.89571E-14 |
| 10 | 0 | -5.02119E-05 | -5.25951E-07 | 1.4617E-08 | -2.12088E-10 | 0 |
| 11 | 0 | 6.50935E-05 | -6.56459E-07 | 1.72763E-08 | -2.31591E-10 | 0 |
| 19 | 0 | -8.51221E-04 | 5.4829E-05 | -2.04718E-06 | 3.39677E-08 | 0 |
| 20 | 0 | -9.97137E-04 | 6.46414E-05 | -2.81691E-06 | 4.92889E-08 | 1.85E-10 |
| 21 | 0 | 1.03098E-04 | -1.27352E-06 | 1.52294E-07 | -2.05158E-09 | 0 |
| 22 | 0 | 1.86735E-04 | -3.27827E-06 | 2.46611E-07 | -3.42263E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.1966 | mm | 0.0168 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5.40362 | mm | 0.0216 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 31.0602 deg, position 1 | 4.7 | mm | 0.094 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 10.2824 | mm | 0.0411 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 5.40362 | mm | 0.0216 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 23.9042 | mm | 0.0956 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 5.40362 | mm | 0.0216 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `ih_1`
  (calculated 2.30357). The patent means something else, or the number was misread.
