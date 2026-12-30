# Zoom lens, 11 elements, 29.1 to 131 mm, f/4.15 to 7.6

- lens: US6108136A/example-5
- source: US6108136A
- example: Example 5, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.1 to 131
- f_number: 4.15 to 7.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Wide-angle zoom lens system". It has 11
elements and 3 aspheric surfaces. The focal length is 29.1 to 131 mm at f/4.15 to 7.6. The table
gives 3 positions.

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
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d12 | d16 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 29.1 | 4.15 | not given | 23.6741 | 34.75 | 2.3259 | 6.5774 | 38.387109 |
| 2 | 70 | 6.34 | not given | 18.3305 | 8.8868 | 4.0848 | 4.6767 | 69.755458 |
| 3 | 131 | 7.6 | not given | 12.2908 | 1 | 6.3544 | 1.8645 | 109.994571 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.3638 | 7 | 1.84666 / 23.78 | element 1, asphere |
| 2 | 53.8382 | 0.5 | air |  |
| 3 | 58.2565 | 1.7 | 1.7725 / 49.6 | element 2, asphere |
| 4 | 20.5135 | d4 | air |  |
| 5 | -60.9835 | 4.7 | 1.6727 / 32.1 | element 3 |
| 6 | -27.4245 | 1.35 | 1.788 / 47.37 | element 4 |
| 7 | -245.7954 | d7 | air |  |
| 8 | 37.416 | 1 | 1.84666 / 23.78 | element 5 |
| 9 | 18.4006 | 4.7 | 1.72916 / 54.68 | element 6 |
| 10 | 400.7791 | 0.15 | air |  |
| 11 | 21.2191 | 6.9 | 1.497 / 81.54 | element 7 |
| 12 | -163.1616 | d12 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | -119.5507 | 3.25 | 1.84666 / 23.78 | element 8 |
| 15 | -14.7627 | 1.2 | 1.801 / 34.97 | element 9 |
| 16 | 40.9988 | d16 | air |  |
| 17 | 134.4054 | 1.25 | 1.7725 / 49.6 | element 10 |
| 18 | 212.6147 | 0.15 | air | asphere |
| 19 | 18.1971 | 1.7 | 1.48749 / 70.23 | element 11 |
| 20 | 21.4921 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 6.0788E-07 | -1.372E-09 | -2.4116E-12 | 4.6638E-16 | 0 |
| 3 | 0 | 1.332E-06 | 6.667E-09 | -4.8886E-12 | 5.3241E-15 | 0 |
| 18 | 0 | 2.9838E-05 | 1.8633E-07 | -2.9434E-09 | 4.456E-11 | -1.9302E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.1 | mm | 0.116 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.3861 | mm | 0.154 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 69.7484 | mm | 0.279 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 131 | mm | 0.524 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 109.9664 | mm | 0.44 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The list of aspheric terms prints "2rd surface". It is the 3rd: the table marks surface 3 as
  aspheric, and only so the picture is sharp.
