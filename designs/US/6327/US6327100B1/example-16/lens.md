# Zoom lens, 10 elements, 38.899 to 195.501 mm, f/4.538 to 15.767

- lens: US6327100B1/example-16
- source: US6327100B1
- example: Example 16 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.899 to 195.501
- f_number: 4.538 to 15.767
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 10 elements and 8
aspheric surfaces. The focal length is 38.899 to 195.501 mm at f/4.538 to 15.767. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d3 | d8 | d13 | d19 |
|---|---|---|---|---|---|---|
| 1 | 38.899 | 4.538 | 2 | 0.83701 | 9.04819 | 7.202 |
| 2 | 63.997 | 7.092 | 4.67508 | 0.277 | 7.37482 | 19.558 |
| 3 | 195.501 | 15.767 | 18.83544 | 7.75213 | 0.355 | 48.98 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.2017 | 2.9 | 1.497 / 81.54 | element 1, asphere |
| 2 | -19.9744 | 1 | 1.8044 / 39.59 | element 2 |
| 3 | -88490 | d3 | air | asphere |
| 4 | -24.4652 | 0.7423 | 1.497 / 81.54 | element 3, asphere |
| 5 | 70.1741 | 1.1274 | air |  |
| 6 | infinity | 0.6 | air | stop |
| 7 | 25.073 | 0.9391 | 1.80518 / 25.42 | element 4, asphere |
| 8 | -58.896 | d8 | air |  |
| 9 | -30.6068 | 0.4 | 1.788 / 47.37 | element 5 |
| 10 | 7.1455 | 2.5 | 1.497 / 81.54 | element 6 |
| 11 | -15.0067 | 1.6465 | air | asphere |
| 12 | -305.2271 | 3 | 1.497 / 81.54 | element 7 |
| 13 | -8.6119 | d13 | air | asphere |
| 14 | -9.6215 | 0.7 | 1.788 / 47.37 | element 8, asphere |
| 15 | 42.3893 | 0.1 | air |  |
| 16 | 37.9381 | 3.6778 | 1.6727 / 32.1 | element 9 |
| 17 | -17.3559 | 3.7777 | air | asphere |
| 18 | -10.4451 | 0.77 | 1.788 | element 10 |
| 19 | -34.2222 | d19 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -3.1325E-05 | -5.9183E-07 | 4.7621E-09 | -2.3762E-10 |
| 3 | 0 | -4.6149E-05 | -3.3764E-07 | 1.8164E-11 | -7.5224E-11 |
| 4 | 0 | -2.0608E-05 | -5.5657E-07 | 1.098E-08 | -1.4641E-10 |
| 7 | 0 | -5.6017E-05 | -8.2392E-08 | 1.4472E-09 | -4.1085E-11 |
| 11 | 0 | 1.4337E-04 | 5.5698E-06 | -1.9751E-07 | 1.1794E-08 |
| 13 | 0 | -4.3762E-05 | -2.1626E-06 | 1.0046E-08 | -1.937E-09 |
| 14 | 0 | 3.8853E-04 | 8.9123E-07 | -1.2769E-08 | 2.298E-10 |
| 17 | 0 | 8.5322E-05 | 9.8306E-08 | -4.3369E-09 | -4.1004E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.899 | mm | 0.156 | printed | Example 16 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 7.202 | mm | 0.233394 | printed | Example 16 in text.md |
| f_2 | focal length | position 2 | 63.997 | mm | 0.256 | printed | Example 16 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 19.558 | mm | 0.383982 | printed | Example 16 in text.md |
| f_3 | focal length | position 3 | 195.501 | mm | 0.782 | printed | Example 16 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 48.98 | mm | 1.173006 | printed | Example 16 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
