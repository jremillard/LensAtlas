# Zoom lens, 17 elements, 16.48 to 131.27 mm, f/3.5 to 5.8

- lens: US7283311B2/table-1
- source: US7283311B2
- example: Table 1, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 131.27
- f_number: 3.5 to 5.8
- half_field_deg: 41.8 to 6.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Wide-angle zoom lens system". It has 17 elements
and 3 aspheric surfaces. The focal length is 16.48 to 131.27 mm at f/3.5 to 5.8, with a half field
of 41.8 to 6.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: behind surface 16, at the distance s16 in the table, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d16 | s16 | d24 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 16.48 | 3.5 | 41.8 | 2.1 | 25.95 | 24.85 | 4.68 | 39.372 |
| 2 | 50 | 5 | 15.6 | 32.8 | 9.85 | 8.75 | 2.41 | 63.52 |
| 3 | 131.27 | 5.8 | 6.1 | 61.87 | 3.06 | 1.96 | 1.49 | 76.064 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 135.739 | 2.2 | 1.84666 / 23.8 | element 1 |
| 2 | 75.977 | 0.23 | air |  |
| 3 | 77.159 | 7.7 | 1.497 / 81.6 | element 2 |
| 4 | -3283.505 | 0.2 | air |  |
| 5 | 62.945 | 5.37 | 1.7725 / 49.6 | element 3 |
| 6 | 151.258 | d6 | air |  |
| 7 | 124.403 | 0.1 | 1.527 / 43.7 | element 4, asphere |
| 8 | 65.008 | 1.1 | 1.835 / 42.8 | element 5 |
| 9 | 12.786 | 7.23 | air |  |
| 10 | -34.461 | 1.5 | 1.82123 / 44 | element 6 |
| 11 | 78.832 | 0.11 | air |  |
| 12 | 36.104 | 4.77 | 1.84666 / 23.8 | element 7 |
| 13 | -30.189 | 0.5 | air |  |
| 14 | -24.634 | 1 | 1.82955 / 43.8 | element 8 |
| 15 | -571.302 | 2.2 | 1.80518 / 25.4 | element 9 |
| 16 | -156.983 | d16 | air |  |
| 17 | 19.297 | 3.44 | 1.4875 / 70.2 | element 10 |
| 18 | -56.037 | 0.5 | air |  |
| 19 | 24.853 | 3.19 | 1.48749 / 70.2 | element 11, asphere |
| 20 | -26.657 | 1.2 | 1.83312 / 35 | element 12 |
| 21 | 121.075 | 2 | air |  |
| 22 | -50.018 | 1.69 | 1.80518 / 25.4 | element 13 |
| 23 | -20.283 | 0.8 | 1.804 / 46.6 | element 14 |
| 24 | 85.511 | d24 | air |  |
| 25 | 46.496 | 4.01 | 1.4875 / 70.2 | element 15 |
| 26 | -22.068 | 0.5 | air |  |
| 27 | 781.528 | 2.3 | 1.60276 / 52.1 | element 16, asphere |
| 28 | -39.535 | 0 | air |  |
| 29 | -40.57 | 1 | 1.84617 / 23.9 | element 17 |
| 30 | -580.231 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | 2.2678E-05 | -4.9468E-08 | 6.5495E-11 |
| 19 | 0 | -2.8095E-06 | 0 | 0 |
| 27 | 0 | -3.9652E-05 | -7.4562E-08 | -5.7795E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | lens table of Table 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.44 | mm | 0.158 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Table 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 63.68 | mm | 0.255 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 131.27 | mm | 0.525 | printed | lens table of Table 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 76.29 | mm | 0.305 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 39.8532),
  `bf_2` (calculated 63.9652). The patent means something else, or the number was misread.
- The patent prints the thickness of surface 29, a glass lens, as 0.00. The other three embodiments
  print 1.00, and with 1.00 the printed fB (39.44, 63.68, 76.29) follows within 0.3 mm. The table
  has 1.
- Stop: the patent puts it 1.1 in front of surface 17.
