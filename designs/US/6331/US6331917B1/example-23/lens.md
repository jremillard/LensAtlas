# Zoom lens, 9 elements, 2.976 to 8.549 mm, f/2.64 to 3.85

- lens: US6331917B1/example-23
- source: US6331917B1
- example: Example 23, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.976 to 8.549
- f_number: 2.64 to 3.85
- half_field_deg: 33.84 to 13.04
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 9 elements and
one aspheric surface. The focal length is 2.976 to 8.549 mm at f/2.64 to 3.85, with a half field of
33.84 to 13.04 degrees. The table gives 3 positions.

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
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d7 | d8 | d13 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 2.976 | 2.64 | 33.84 | 0.45 | 6.18 | 3.61 | 1.07 | 2.909384 |
| 2 | 5.065 | 3.01 | not given | 3.82 | 2.81 | 2.46 | 1.67 | 3.461642 |
| 3 | 8.549 | 3.85 | 13.04 | 5.95 | 0.68 | 0.59 | 2.49 | 4.521775 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.405 | 1.98 | 1.48749 / 70.23 | element 1 |
| 2 | infinity | d2 | air |  |
| 3 | 15.574 | 0.45 | 1.84666 / 23.78 | element 2 |
| 4 | 3.425 | 1.88 | air |  |
| 5 | -11.707 | 0.43 | 1.48749 / 70.23 | element 3 |
| 6 | 4.402 | 1.51 | 1.84666 / 23.78 | element 4 |
| 7 | 34.871 | d7 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | 4.077 | 1.55 | 1.58913 / 61.28 | element 5, asphere |
| 10 | -12.99 | 0.09 | air |  |
| 11 | 6.194 | 1.4 | 1.7725 / 49.6 | element 6 |
| 12 | 36.559 | 0.41 | 1.84666 / 23.78 | element 7 |
| 13 | 2.869 | d13 | air |  |
| 14 | 7.598 | 1.14 | 1.804 / 46.57 | element 8 |
| 15 | -10.188 | 0.41 | air |  |
| 16 | -6.224 | 0.45 | 1.84666 / 23.78 | element 9 |
| 17 | -9.384 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 9 | 0 | -2.68388E-03 | 8.86517E-05 | -6.80012E-05 | 1.654E-05 | -1.50666E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.976 | mm | 0.0119 | printed | lens table of Example 23 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.91 | mm | 0.0116 | printed | lens table of Example 23 in text.md |
| f_2 | focal length | position 2 | 5.065 | mm | 0.0203 | printed | lens table of Example 23 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 3.47 | mm | 0.0139 | printed | lens table of Example 23 in text.md |
| f_3 | focal length | position 3 | 8.549 | mm | 0.0342 | printed | lens table of Example 23 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 4.54 | mm | 0.0182 | printed | lens table of Example 23 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_3` (calculated 4.52178). The
  patent means something else, or the number was misread.
