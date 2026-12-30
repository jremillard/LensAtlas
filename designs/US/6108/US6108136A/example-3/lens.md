# Zoom lens, 11 elements, 29.1 to 131.0002 mm, f/3.975 to 7.688

- lens: US6108136A/example-3
- source: US6108136A
- example: Example 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.1 to 131.0002
- f_number: 3.975 to 7.688
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Wide-angle zoom lens system". It has 11
elements and 5 aspheric surfaces. The focal length is 29.1 to 131.0002 mm at f/3.975 to 7.688. The
table gives 3 positions.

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
| 1 | 29.1 | 3.975 | not given | 31.05 | 24.95 | 1 | 3.2419 | 38.417846 |
| 2 | 70.0001 | 6.31 | not given | 16.1816 | 8.0674 | 1.716 | 3.2148 | 69.024615 |
| 3 | 131.0002 | 7.688 | not given | 11.7 | 1 | 2.9034 | 1.6632 | 110.106902 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.8815 | 6 | 1.7859 / 44.2 | element 1, asphere |
| 2 | 663.069 | 1 | air |  |
| 3 | 205.0203 | 1.7 | 1.7725 / 49.6 | element 2, asphere |
| 4 | 23.4692 | d4 | air |  |
| 5 | 33.3683 | 8.15 | 1.6727 / 32.1 | element 3 |
| 6 | -24.5633 | 1.7 | 1.7859 / 44.2 | element 4 |
| 7 | 38.2993 | d7 | air | asphere |
| 8 | 33.5019 | 1.5 | 1.80518 / 25.42 | element 5 |
| 9 | 14.8596 | 6.5 | 1.7725 / 49.6 | element 6 |
| 10 | 816.683 | 0.15 | air |  |
| 11 | 19.5734 | 4.7 | 1.497 / 81.54 | element 7, asphere |
| 12 | -72.5284 | d12 | air |  |
| 13 | infinity | 1.1 | air | stop |
| 14 | -63.0566 | 3.5 | 1.84666 / 23.78 | element 8 |
| 15 | -14.0979 | 1.44 | 1.801 / 34.97 | element 9 |
| 16 | 27.5469 | d16 | air |  |
| 17 | 41.4504 | 1.5 | 1.72916 / 54.68 | element 10 |
| 18 | 46.4736 | 0.15 | air | asphere |
| 19 | 16.349 | 1.6 | 1.48749 / 70.23 | element 11 |
| 20 | 18.8579 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 2.7343E-06 | -6.6012E-09 | 1.1178E-12 | 5.3972E-16 | 0 |
| 3 | 0 | -3.6323E-06 | 1.8262E-08 | -1.9739E-11 | 1.4953E-14 | 0 |
| 7 | 0 | -3.5896E-06 | 2.3576E-09 | -3.2484E-11 | 2.5204E-14 | 0 |
| 11 | 0 | 3.7474E-06 | 8.3047E-09 | -1.7961E-10 | 9.4037E-14 | 0 |
| 18 | 0 | 4.6802E-05 | 1.4362E-07 | 1.2427E-10 | 5.1066E-12 | 5.976E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.1 | mm | 0.116 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.4174 | mm | 0.154 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 70.0001 | mm | 0.28 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 69.0232 | mm | 0.276 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 131.0002 | mm | 0.524 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 110.101 | mm | 0.44 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The list of aspheric terms prints "2rd surface". It is the 3rd: the table marks surface 3 as
  aspheric, and only so the picture is sharp.
