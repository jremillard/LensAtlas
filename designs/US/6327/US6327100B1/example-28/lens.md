# Zoom lens, 11 elements, 38.9 to 195.5 mm, f/4.68 to 15.16

- lens: US6327100B1/example-28
- source: US6327100B1
- example: Example 28, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.9 to 195.5
- f_number: 4.68 to 15.16
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 11 elements and 9
aspheric surfaces. The focal length is 38.9 to 195.5 mm at f/4.68 to 15.16. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d5 | d7 | d10 | d15 | d21 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 38.9 | 4.682 | not given | 0.377 | 2 | 1.02966 | 2.06965 | 9.83203 | 7.124146 |
| 2 | 75.994 | 7.887 | not given | 3.40901 | 3.33979 | 2.34774 | 0.84963 | 7.35444 | 26.622381 |
| 3 | 195.5 | 15.157 | not given | 0.77 | 19.02364 | 0.88 | 8.86434 | 0.55 | 52.537204 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.3538 | 1.15 | 1.581244 / 40.75 | element 1 |
| 2 | 30.5183 | d2 | air |  |
| 3 | 116.7105 | 2.455 | 1.497 / 81.54 | element 2, asphere |
| 4 | -14.1353 | 1 | 1.801 / 34.97 | element 3 |
| 5 | -40.4249 | d5 | air | asphere |
| 6 | -23.1325 | 0.9 | 1.7725 / 49.6 | element 4, asphere |
| 7 | 307.8116 | d7 | air |  |
| 8 | infinity | 0.6 | air | stop |
| 9 | 28.543 | 1.45 | 1.69895 / 30.13 | element 5, asphere |
| 10 | -26.0382 | d10 | air |  |
| 11 | -26.0579 | 0.65 | 1.788 / 47.37 | element 6 |
| 12 | 9.5547 | 2.25 | 1.497 / 81.54 | element 7 |
| 13 | -20.2569 | 0.1 | air | asphere |
| 14 | 45.7262 | 4.1 | 1.497 / 81.54 | element 8 |
| 15 | -10.5876 | d15 | air | asphere |
| 16 | -10.8438 | 0.73 | 1.788 / 47.37 | element 9, asphere |
| 17 | 101.3343 | 0.05 | air |  |
| 18 | 138.1544 | 3 | 1.80518 / 25.42 | element 10 |
| 19 | -22.6461 | 3.77 | air | asphere |
| 20 | -10.7522 | 0.55 | 1.788 / 47.37 | element 11, asphere |
| 21 | -34 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -4.2216E-05 | -3.4001E-07 | 5.2219E-09 | -8.2945E-11 |
| 5 | 0 | -4.9522E-05 | -2.2537E-07 | 4.3427E-09 | -5.4843E-11 |
| 6 | 0 | -2.0608E-05 | -5.5658E-07 | 1.098E-08 | -1.4641E-10 |
| 9 | 0 | -4.52E-05 | 9.7792E-08 | 7.161E-09 | -2.1245E-10 |
| 13 | 0 | 9.4868E-05 | 3.2005E-06 | -5.4224E-08 | 3.8493E-09 |
| 15 | 0 | -3.3742E-05 | -2.1472E-06 | 1.8856E-08 | -1.2064E-09 |
| 16 | 0 | 2.7807E-04 | 1.4022E-06 | -2.4666E-08 | 2.2446E-10 |
| 19 | 0 | 1.5409E-05 | 8.7408E-07 | -1.3045E-08 | 5.916E-11 |
| 20 | 0 | -4.1301E-05 | 2.1001E-07 | -1.955E-09 | 2.3273E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.9 | mm | 0.156 | printed | lens table of Example 28 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.118 | mm | 0.0285 | printed | lens table of Example 28 in text.md |
| f_2 | focal length | position 2 | 75.994 | mm | 0.304 | printed | lens table of Example 28 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 26.6 | mm | 0.106 | printed | lens table of Example 28 in text.md |
| f_3 | focal length | position 3 | 195.5 | mm | 0.782 | printed | lens table of Example 28 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 52.376 | mm | 0.21 | printed | lens table of Example 28 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
