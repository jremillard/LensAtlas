# Zoom lens, 15 elements, 10.46 to 109.74 mm, f/3.44 to 5.82

- lens: US8619373B2/example-12
- source: US8619373B2
- example: Example 12, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 10.46 to 109.74
- f_number: 3.44 to 5.82
- half_field_deg: 40.58 to 4.37
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus equipped therewith,
and method for manufacturing zoom lens". It has 15 elements and 3 aspheric surfaces. The focal
length is 10.46 to 109.74 mm at f/3.44 to 5.82, with a half field of 40.58 to 4.37 degrees. The
table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d21 | d28 | d34 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10.46 | 3.44 | 40.575 | 1.215 | 19.3561 | 3.9839 | 16.6826 | 0.499801 |
| 2 | 18.17 | 4.1 | 24.765 | 7.1571 | 11.5968 | 3.1655 | 25.4596 | 0.499664 |
| 3 | 37.76 | 5.28 | 12.46 | 16.9157 | 5.901 | 2.4256 | 40.0551 | 0.499138 |
| 4 | 109.74 | 5.82 | 4.37 | 35.4168 | 1.1431 | 1.7341 | 46.1067 | 0.498714 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.9132 | 1.2 | 1.92286 / 20.88 | element 1 |
| 2 | 40.4059 | 4.45 | 1.497 / 81.54 | element 2 |
| 3 | -1897.1986 | 0.5 | air |  |
| 4 | 40.4477 | 2.8 | 1.64 / 60.08 | element 3 |
| 5 | 98.7042 | d5 | air |  |
| 6 | 370.5922 | 1 | 1.80139 / 45.45 | element 4 |
| 7 | 9.5194 | 3.8 | air | asphere |
| 8 | -97.8941 | 0.85 | 1.816 / 46.62 | element 5 |
| 9 | 20.0558 | 0.1 | air |  |
| 10 | 16.4401 | 3.55 | 1.8081 / 22.76 | element 6 |
| 11 | -33.737 | 0.45 | air |  |
| 12 | -24.3486 | 0.85 | 1.7725 / 49.6 | element 7 |
| 13 | 63.0598 | d13 | air |  |
| 14 | infinity | 0.5 | air | stop |
| 15 | 15.4466 | 2.2 | 1.60311 / 60.64 | element 8 |
| 16 | -53.3583 | 0.5 | air |  |
| 17 | 24.0825 | 2.4 | 1.497 / 81.54 | element 9 |
| 18 | -18.9991 | 0.8 | 1.883 / 40.76 | element 10 |
| 19 | -134.6538 | 2.1 | air |  |
| 20 | -14.6682 | 1 | 1.8061 / 40.73 | element 11 |
| 21 | -75.0591 | d21 | air | asphere |
| 22 | 24.3229 | 3.3 | 1.61881 / 63.85 | element 12 |
| 23 | -20.3832 | 0.5 | air | asphere |
| 24 | 504.3896 | 2.95 | 1.603 / 65.44 | element 13 |
| 25 | -10.3821 | 0.8 | 1.7725 / 49.6 | element 14 |
| 26 | 156.6977 | 1.38 | air |  |
| 27 | -17.0835 | 1.7 | 1.51633 / 64.14 | element 15 |
| 28 | -13.0447 | d28 | air |  |
| 29 | infinity | 1 | 1.5168 / 64.12 |  |
| 30 | infinity | 1.5 | air |  |
| 31 | infinity | 1.87 | 1.5168 / 64.12 |  |
| 32 | infinity | 0.4 | air |  |
| 33 | infinity | 0.7 | 1.5168 / 64.12 |  |
| 34 | infinity | d34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -0.0478 | -3.8614E-05 | -7.2033E-07 | 6.1427E-09 | -1.5661E-10 |
| 21 | 7.3591 | -1.1844E-04 | -1.3067E-06 | 2.2047E-08 | -2.6218E-10 |
| 23 | -4.9075 | 1.2366E-04 | 1.4884E-06 | -2.0992E-08 | 2.4454E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.46 | mm | 0.0418 | printed | lens table of Example 12 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 21.44 | mm | 0.0858 | printed | lens table of Example 12 in text.md |
| ih_1 | image height of the chief ray, magnitude | 40.575 deg, position 1 | 8.5 | mm | 0.17 | printed | lens table of Example 12 in text.md |
| f_2 | focal length | position 2 | 18.17 | mm | 0.0727 | printed | lens table of Example 12 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 30.21 | mm | 0.121 | printed | lens table of Example 12 in text.md |
| f_3 | focal length | position 3 | 37.76 | mm | 0.151 | printed | lens table of Example 12 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 44.81 | mm | 0.179 | printed | lens table of Example 12 in text.md |
| f_4 | focal length | position 4 | 109.74 | mm | 0.439 | printed | lens table of Example 12 in text.md |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 50.86 | mm | 0.203 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih_1` (calculated 8.02568). The
  patent means something else, or the number was misread.
- A4 of surface 7 is printed as +3.8614E-05. All other examples have a negative term there, and with
  the minus sign real rays at position 4 meet within 0.003 mm instead of 0.35 mm. So the table has
  -3.8614E-05.
