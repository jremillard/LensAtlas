# Zoom lens, 7 elements, 38.901 to 131.002 mm, f/4.43 to 11.46

- lens: US6342975B1/example-3
- source: US6342975B1
- example: Example 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.901 to 131.002
- f_number: 4.43 to 11.46
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 7 elements and 7
aspheric surfaces. The focal length is 38.901 to 131.002 mm at f/4.43 to 11.46. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d15 |
|---|---|---|---|---|---|---|
| 1 | 38.901 | 4.428 | not given | 0.5 | 13.2658 | 7.094568 |
| 2 | 76.551 | 7.124 | not given | 7.5068 | 4.7637 | 33.579434 |
| 3 | 131.002 | 11.465 | not given | 11.4921 | 0.1659 | 70.29623 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.3746 | 1.6728 | 1.7725 / 49.6 | element 1, asphere |
| 2 | 18.4586 | 0.4358 | air | asphere |
| 3 | 37.2888 | 2.7 | 1.497 / 81.54 | element 2 |
| 4 | -37.7498 | d4 | air | asphere |
| 5 | -398.5106 | 0.409 | 1.65412 / 39.69 | element 3 |
| 6 | 11.4046 | 0.1 | air |  |
| 7 | 9.2814 | 3.9125 | 1.6393 / 44.87 | element 4 |
| 8 | 25.8398 | 1 | air | asphere |
| 9 | infinity | 3.0367 | air | stop |
| 10 | 843.7291 | 1.65 | 1.48749 / 70.23 | element 5 |
| 11 | -13.4647 | d11 | air |  |
| 12 | -10.5541 | 5.1496 | 1.84666 / 23.78 | element 6, asphere |
| 13 | -11.4487 | 0.355 | air | asphere |
| 14 | -11.3599 | 0.8 | 1.618 / 63.33 | element 7, asphere |
| 15 | -76.8658 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.6734E-04 | -2.9845E-06 | 2.0759E-08 | 9.3091E-11 |
| 2 | 0 | -2.9397E-04 | -3.9853E-06 | 4.513E-08 | 1.238E-11 |
| 4 | 0 | -4.4297E-05 | 1.2643E-06 | 3.7315E-09 | -2.7993E-10 |
| 8 | 0 | 1.9748E-04 | 2.7669E-06 | -2.3551E-08 | 1.6178E-10 |
| 12 | -0.0057 | 1.0379E-04 | 1.4137E-06 | -1.2929E-08 | 1.2333E-10 |
| 13 | 0 | -1.7801E-05 | 4.2294E-06 | -4.5896E-08 | 2.2032E-10 |
| 14 | 0 | -6.321E-05 | 5.3959E-06 | -6.0427E-08 | 2.8507E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.901 | mm | 0.156 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.098 | mm | 0.0284 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 76.551 | mm | 0.306 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 33.594 | mm | 0.134 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 131.002 | mm | 0.524 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 70.341 | mm | 0.281 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
