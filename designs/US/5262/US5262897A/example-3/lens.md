# Zoom lens, 10 elements, 29.1 to 102.5 mm, f/3.5 to 6.5

- lens: US5262897A/example-3
- source: US5262897A
- example: Example 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.1 to 102.5
- f_number: 3.5 to 6.5
- half_field_deg: 36.6 to 11.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 10 elements and
one aspheric surface. The focal length is 29.1 to 102.5 mm at f/3.5 to 6.5, with a half field of
36.6 to 11.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d17 | d19 |
|---|---|---|---|---|---|---|
| 1 | 29.1 | 3.5 | 36.6 | 49.997 | 1.741 | 8.99564 |
| 2 | 54 | 4.8 | 21.8 | 18.864 | 14.072 | 10.151169 |
| 3 | 102.5 | 6.5 | 11.9 | 1.098 | 37.159 | 15.225823 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 148.1478 | 1.804 | 1.834 / 37.16 | element 1 |
| 2 | 32.5257 | 6.0005 | air |  |
| 3 | 100.2553 | 1.6164 | 1.834 / 37.16 | element 2 |
| 4 | 39.7545 | 3.0004 | air |  |
| 5 | 37.5499 | 6.0005 | 1.84666 / 23.78 | element 3 |
| 6 | 123.3795 | d6 | air |  |
| 7 | 21.6039 | 5.5009 | 1.56883 / 56.34 | element 4 |
| 8 | -49.604 | 1.8 | 1.84666 / 23.78 | element 5 |
| 9 | -95.0738 | 1 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 25.8921 | 5.7859 | 1.49782 / 66.83 | element 6, asphere |
| 12 | -30.7152 | 1.5 | 1.834 / 37.16 | element 7 |
| 13 | 42.6611 | 8.1819 | air |  |
| 14 | 458.1502 | 5.4035 | 1.5927 / 35.29 | element 8 |
| 15 | -34.066 | 9.8173 | air |  |
| 16 | -12.8529 | 1 | 1.7859 / 44.18 | element 9 |
| 17 | -45.3334 | d17 | air |  |
| 18 | 4337.1321 | 6 | 1.63636 / 35.37 | element 10 |
| 19 | -61.5087 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | -9.2778E-06 | -2.6616E-08 | -1.9373E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.1 | mm | 0.116 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 54 | mm | 0.216 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 10.1 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 102.5 | mm | 0.41 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 15.2 | mm | 0.0608 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 10.1512). The
  patent means something else, or the number was misread.
