# Zoom lens, 13 elements, 3.96 to 135.24 mm, f/3.11 to 5.9

- lens: US9304303B2/example-8
- source: US9304303B2
- example: Example 8, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.96 to 135.24
- f_number: 3.11 to 5.9
- half_field_deg: 45.3 to 1.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by KONICA MINOLTA, INC. from the patent "Zoom lens system, imaging optical device, and
digital apparatus". It has 13 elements and 6 aspheric surfaces. The focal length is 3.96 to 135.24
mm at f/3.11 to 5.9, with a half field of 45.3 to 1.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d19 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.96 | 3.11 | 45.3 | 0.6 | 37.763 | 5.278 | 4.808 | 2.507207 |
| 2 | 23.14 | 5.01 | 9.8 | 24.917 | 12.07 | 8.518 | 16.773 | 2.514105 |
| 3 | 135.24 | 5.9 | 1.7 | 45.243 | 1.837 | 16.583 | 18.56 | 2.505888 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.133 | 1.4 | 1.91082 / 35.25 | element 1 |
| 2 | 38.068 | 5.492 | 1.497 / 81.61 | element 2 |
| 3 | -336.115 | 0.1 | air |  |
| 4 | 36.95 | 4.513 | 1.618 / 63.39 | element 3 |
| 5 | 260.776 | d5 | air |  |
| 6 | 150.57 | 0.7 | 1.883 / 40.8 | element 4 |
| 7 | 7.972 | 4.442 | air |  |
| 8 | -16.831 | 0.7 | 1.85135 / 40.1 | element 5, asphere |
| 9 | 24.193 | 0.08 | air | asphere |
| 10 | 28.201 | 2.001 | 1.94595 / 17.98 | element 6 |
| 11 | -32.321 | d11 | air |  |
| 12 | infinity | 1.33 | air | stop |
| 13 | 7.942 | 3.37 | 1.72903 / 54.04 | element 7, asphere |
| 14 | -65.147 | 0.1 | air | asphere |
| 15 | 31.845 | 1.002 | 1.85026 / 32.29 | element 8 |
| 16 | 7.744 | 0.809 | air |  |
| 17 | 12.361 | 1.377 | 2.00069 / 25.46 | element 9 |
| 18 | 5.751 | 1.615 | 1.64769 / 33.84 | element 10 |
| 19 | 140.689 | d19 | air |  |
| 20 | 15.94 | 1.997 | 1.56883 / 56.04 | element 11 |
| 21 | -60.13 | 0.8 | 1.91082 / 35.25 | element 12 |
| 22 | 68.478 | d22 | air |  |
| 23 | -57.448 | 1.75 | 1.53048 / 55.72 | element 13, asphere |
| 24 | -24.091 | 0.6 | air | asphere |
| 25 | infinity | 0.6 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -8.1577446E-04 | 2.9515896E-05 | -5.2806794E-07 | 3.2242657E-09 |
| 9 | 0 | -8.139701E-04 | 3.3215788E-05 | -6.5385166E-07 | 5.1167455E-09 |
| 13 | 0.0192 | -1.6055191E-04 | -3.506134E-06 | 5.2149723E-08 | -3.4150813E-09 |
| 14 | 0 | 3.1171734E-05 | -1.9424587E-06 | 4.5827221E-08 | -3.1161108E-09 |
| 23 | 0 | -1.2118886E-05 | 7.4955612E-06 | -3.1696535E-06 | 7.7455297E-08 |
| 24 | 0 | 3.0787651E-04 | -8.9968884E-06 | -3.119666E-06 | 8.483721E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.96 | mm | 0.0158 | printed | lens table of Example 8 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.51 | mm | 0.01 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 23.14 | mm | 0.0926 | printed | lens table of Example 8 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.53 | mm | 0.0116 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 135.24 | mm | 0.541 | printed | lens table of Example 8 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.52 | mm | 0.0676 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 2.51411). The
  patent means something else, or the number was misread.
