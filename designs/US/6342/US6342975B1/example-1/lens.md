# Zoom lens, 7 elements, 38.9 to 145.15 mm, f/4.62 to 12.75

- lens: US6342975B1/example-1
- source: US6342975B1
- example: Example 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.9 to 145.15
- f_number: 4.62 to 12.75
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 7 elements and 7
aspheric surfaces. The focal length is 38.9 to 145.15 mm at f/4.62 to 12.75. The table gives 3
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
| 1 | 38.9 | 4.617 | not given | 0.5 | 14.0868 | 9.201681 |
| 2 | 76.1 | 7.614 | not given | 6.1211 | 7.108 | 34.502105 |
| 3 | 145.15 | 12.752 | not given | 9.6928 | 2.8567 | 80.088719 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.9157 | 2.2304 | 1.72916 / 54.68 | element 1, asphere |
| 2 | 20.4736 | 0.5548 | air | asphere |
| 3 | 52.4437 | 2.7 | 1.497 / 81.54 | element 2, asphere |
| 4 | -26.6843 | d4 | air |  |
| 5 | -26.2707 | 0.46 | 1.762 / 40.1 | element 3 |
| 6 | 16.1652 | 0.1 | air |  |
| 7 | 11.1078 | 3.7689 | 1.6393 / 44.87 | element 4 |
| 8 | -374.8801 | 1.25 | air | asphere |
| 9 | infinity | 0.85 | air | stop |
| 10 | -102.9183 | 1.65 | 1.48749 / 70.23 | element 5 |
| 11 | -11.3908 | d11 | air |  |
| 12 | -10.1856 | 3.7369 | 1.84666 / 23.78 | element 6, asphere |
| 13 | -10.1283 | 0.155 | air | asphere |
| 14 | -10.0505 | 0.8 | 1.618 / 63.33 | element 7, asphere |
| 15 | -160.8158 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.7641E-04 | -2.7527E-06 | 2.9213E-08 | -4.1486E-11 |
| 2 | 0 | -2.7845E-04 | -4.5362E-06 | 4.2557E-08 | 4.0708E-10 |
| 3 | 0 | 8.7655E-05 | -2.2755E-06 | -3.4745E-08 | 1.2212E-09 |
| 8 | 0 | 2.2493E-04 | 3.2015E-06 | -1.1378E-07 | 2.573E-09 |
| 12 | 0 | 1.2505E-04 | 8.6413E-07 | -4.7503E-09 | 5.9384E-11 |
| 13 | 0 | 8.1073E-05 | 3.4403E-06 | -4.1582E-08 | 2.8978E-10 |
| 14 | 0 | 6.287E-05 | 4.113E-06 | -5.1469E-08 | 3.5889E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.9 | mm | 0.156 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.202 | mm | 0.0368 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 76.1 | mm | 0.304 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 34.505 | mm | 0.138 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 145.15 | mm | 0.581 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 80.097 | mm | 0.32 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
