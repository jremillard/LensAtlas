# Zoom lens, 4 elements, 40 to 60 mm, f/5.6 to 7.11

- lens: US5353160A/example-3
- source: US5353160A
- example: Example 3, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 40 to 60
- f_number: 5.6 to 7.11
- half_field_deg: 28.4 to 19.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Three-unit compact zoom lens system". It
has 4 elements and 3 aspheric surfaces. The focal length is 40 to 60 mm at f/5.6 to 7.11, with a
half field of 28.4 to 19.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d9 |
|---|---|---|---|---|---|---|
| 1 | 40 | 5.6 | 28.4 | 4.516 | 9.084 | 10.824055 |
| 2 | 49 | 6.31 | 23.8 | 8.026 | 5.574 | 17.083768 |
| 3 | 60 | 7.11 | 19.8 | 11.213 | 2.387 | 24.45754 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.236 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 11.204 | 0.75 | air |  |
| 3 | 11.748 | 4.21 | 1.56873 / 63.16 | element 2, asphere |
| 4 | 32.358 | d4 | air |  |
| 5 | infinity | 8.16 | air | stop |
| 6 | -151.832 | 2.48 | 1.6516 / 58.52 | element 3 |
| 7 | -19.67 | d7 | air | asphere |
| 8 | -12.63 | 1.6 | 1.55232 / 63.75 | element 4, asphere |
| 9 | -92.257 | d9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -5.1487E-06 | 7.2698E-09 | 8.7214E-11 | 0 |
| 7 | 0 | 7.9969E-05 | -1.1419E-06 | 1.8067E-08 | -1.1786E-10 |
| 8 | 0 | 1.4016E-04 | -5.6948E-07 | 5.0224E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40 | mm | 0.16 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.82 | mm | 0.0433 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 49 | mm | 0.196 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 17.08 | mm | 0.0683 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 60 | mm | 0.24 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 24.46 | mm | 0.0978 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Corrected misprint:** the aspheric term A6 of surface 8 is -5.6948E-07, not 5.6948E-07; the sign
  is wrong in the patent. Traced with TrueRay, the light spots from the middle to the edge of the
  field are now at position 1 14, 36, 44, 74; at position 2 12, 36, 43, 63; at position 3 10, 25,
  29, 47 micrometers (rms radius); with the printed value they are 14, 113, 380, 1794; 13, 1e+02,
  285, 1222; 11, 74, 186, 620. No other single wrong digit, sign or power of ten in the table does
  as well, and the printed focal lengths don't depend on this value.
