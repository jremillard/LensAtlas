# Zoom lens, 18 elements, 24.8 to 67.9 mm, f/3.5

- lens: US12140739B2/example-3
- source: US12140739B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.8 to 67.9
- f_number: 3.5
- half_field_deg: 42.55 to 17.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus and method
for manufacturing the zoom optical system". It has 18 elements and 4 aspheric surfaces. The focal
length is 24.8 to 67.9 mm at f/3.5, with a half field of 42.55 to 17.2 degrees. The table gives 3
positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d26 | d30 | d32 | d34 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 24.8 | 3.5 | 42.55 | 2 | 22.225 | 2.386 | 10.756 | 3.151 | 11.755741 |
| 2 | 50 | 3.5 | 22.8 | 18.585 | 5.535 | 3.229 | 9.234 | 14.573 | 18.251601 |
| 3 | 67.9 | 3.5 | 17.2 | 26.409 | 2 | 2 | 9.377 | 22.575 | 23.912021 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 800 | 2.5 | 1.84666 / 23.8 | element 1 |
| 2 | 149.2823 | 3 | 1.59319 / 67.9 | element 2 |
| 3 | 205.0385 | 0.2 | air |  |
| 4 | 75.1891 | 6.257 | 1.816 / 46.59 | element 3 |
| 5 | 947.1276 | d5 | air |  |
| 6 | 500 | 2 | 1.67798 / 54.89 | element 4, asphere |
| 7 | 18.8391 | 14.459 | air |  |
| 8 | -25.1985 | 1.2 | 1.59319 / 67.9 | element 5 |
| 9 | -118.4665 | 0.2 | air |  |
| 10 | 97.8539 | 3.812 | 1.85 / 27.03 | element 6 |
| 11 | -61.2035 | 1.947 | air |  |
| 12 | -28.1128 | 1.2 | 1.603 / 65.44 | element 7 |
| 13 | -45.1446 | d13 | air |  |
| 14 | infinity | 1.5 | air | stop |
| 15 | 39.0407 | 5.431 | 1.7552 / 27.57 | element 8 |
| 16 | -150.531 | 0.2 | air |  |
| 17 | 27.2134 | 6.774 | 1.49782 / 82.57 | element 9 |
| 18 | -75.8975 | 1.3 | 2.00069 / 25.46 | element 10 |
| 19 | 65.0385 | 2.024 | air |  |
| 20 | 112.8457 | 3.574 | 1.66755 / 41.87 | element 11, asphere |
| 21 | -42.5203 | 0.29 | air |  |
| 22 | -65.7387 | 1.2 | 1.85478 / 24.8 | element 12 |
| 23 | 18.5 | 7.483 | 1.49782 / 82.57 | element 13 |
| 24 | -72.54 | 3.463 | air |  |
| 25 | 94.8511 | 5.524 | 1.72825 / 28.38 | element 14 |
| 26 | -33.9997 | d26 | air | asphere |
| 27 | -157.1254 | 2.312 | 1.94594 / 17.98 | element 15 |
| 28 | -66.1574 | 0.2 | air |  |
| 29 | 77.0731 | 1.2 | 1.804 / 46.6 | element 16 |
| 30 | 30.184 | d30 | air |  |
| 31 | -20 | 1.3 | 1.9515 / 29.83 | element 17, asphere |
| 32 | -39.9506 | d32 | air |  |
| 33 | 389.0189 | 2.631 | 1.84666 / 23.8 | element 18 |
| 34 | -287.6232 | d34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 9.81697E-06 | -1.0868E-08 | 1.23597E-11 | -2.17136E-15 |
| 20 | 0 | -2.26533E-05 | 5.36979E-09 | 1.47314E-11 | -1.43415E-14 |
| 26 | 0 | 2.62785E-07 | -1.29286E-08 | -4.7423E-12 | -5.7902E-14 |
| 31 | 0 | 1.10646E-06 | -1.33919E-08 | 2.15561E-11 | -5.38428E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.8 | mm | 0.0992 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 11.75 | mm | 0.047 | printed | lens table of Example 3 in text.md |
| ih_1 | image height of the chief ray, magnitude | 42.55 deg, position 1 | 21.6 | mm | 0.432 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 18.25 | mm | 0.073 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 23.91 | mm | 0.0956 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
