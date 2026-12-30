# Zoom lens, 9 elements, 38.901 to 170.51 mm, f/4.82 to 13.29

- lens: US6327100B1/example-14
- source: US6327100B1
- example: Example 14, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.901 to 170.51
- f_number: 4.82 to 13.29
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 9 elements and 6
aspheric surfaces. The focal length is 38.901 to 170.51 mm at f/4.82 to 13.29. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d12 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 38.901 | 4.821 | not given | 2 | 4.05726 | 6.6182 | 7.189508 |
| 2 | 76.003 | 7.911 | not given | 8.28701 | 2.79254 | 3.85187 | 23.543402 |
| 3 | 170.51 | 13.286 | not given | 16.24547 | 3.45195 | 0.70625 | 54.665205 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.3382 | 2.5556 | 1.497 / 81.54 | element 1, asphere |
| 2 | -32.881 | 0.1 | air |  |
| 3 | -32.881 | 1 | 1.788 / 47.37 | element 2 |
| 4 | 146.7425 | d4 | air |  |
| 5 | -34.4464 | 0.8259 | 1.788 / 47.37 | element 3, asphere |
| 6 | 31.0427 | 1.2343 | air |  |
| 7 | infinity | 0.6 | air | stop |
| 8 | 28.7619 | 0.9265 | 1.75251 / 27.33 | element 4, asphere |
| 9 | -33.6187 | d9 | air |  |
| 10 | 29.7595 | 0.7123 | 1.80518 / 25.42 | element 5 |
| 11 | 10.199 | 4 | 1.48749 / 70.23 | element 6 |
| 12 | -10.3343 | d12 | air | asphere |
| 13 | -8.3096 | 0.7 | 1.788 / 47.37 | element 7, asphere |
| 14 | 61.6854 | 0.1 | air |  |
| 15 | 73.2586 | 3.7 | 1.84666 / 23.78 | element 8 |
| 16 | -18.5768 | 3.8 | air | asphere |
| 17 | -10.0069 | 0.77 | 1.788 / 47.37 | element 9 |
| 18 | -23.5186 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 3.1413E-06 | -3.231E-08 | 2.1936E-09 | -1.6581E-11 |
| 5 | 0 | -2.0608E-05 | -5.5658E-07 | 1.098E-08 | -1.4641E-10 |
| 8 | 0 | -6.2449E-05 | -1.4278E-06 | 9.6247E-08 | -3.4425E-09 |
| 12 | 0 | 6.0235E-05 | -2.3375E-07 | -6.03E-08 | 8.9424E-10 |
| 13 | 0 | 3.8259E-04 | 2.8864E-06 | -9.9366E-08 | 2.0212E-09 |
| 16 | 0 | 2.6439E-05 | 9.2963E-08 | -1.5396E-08 | 8.7003E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.901 | mm | 0.156 | printed | lens table of Example 14 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.19 | mm | 0.0288 | printed | lens table of Example 14 in text.md |
| f_2 | focal length | position 2 | 76.003 | mm | 0.304 | printed | lens table of Example 14 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 23.544 | mm | 0.0942 | printed | lens table of Example 14 in text.md |
| f_3 | focal length | position 3 | 170.51 | mm | 0.682 | printed | lens table of Example 14 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 54.667 | mm | 0.219 | printed | lens table of Example 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 5 is printed as 34.4464 and taken as -34.4464. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  at every position and the sharpest picture.
