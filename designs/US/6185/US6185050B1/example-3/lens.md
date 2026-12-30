# Zoom lens, 6 elements, 22.76 to 58.47 mm, f/3.9 to 10.09

- lens: US6185050B1/example-3
- source: US6185050B1
- example: Example 3, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 22.76 to 58.47
- f_number: 3.9 to 10.09
- half_field_deg: 36.94 to 16.48
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Corporation from the patent "Zoom lens having two lens groups". It has 6
elements and 4 aspheric surfaces. The focal length is 22.76 to 58.47 mm at f/3.9 to 10.09, with a
half field of 36.94 to 16.48 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.6 behind surface 7, as printed in the patent.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 22.76 | 3.9 | 36.935 | 10.1 | 3.594626 |
| 2 | 35.24 | not given | not given | 6.04 | 14.430431 |
| 3 | 58.47 | 10.09 | 16.485 | 3.1 | 34.571113 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | 1.834 / 37.2 | element 1 |
| 2 | 35.08 | 0.9 | air |  |
| 3 | 36.014 | 1.5 | 1.583 / 30 | element 2, asphere |
| 4 | 35.462 | 5.88 | air | asphere |
| 5 | 15.665 | 0.8 | 1.834 / 37.2 | element 3 |
| 6 | 11.502 | 3.33 | 1.48749 / 70.2 | element 4 |
| 7 | -10.284 | d7 | air | asphere |
| 8 | -81.497 | 1.7 | 1.497 / 56 | element 5, asphere |
| 9 | -92.585 | 5.55 | air |  |
| 10 | -8.381 | 1.2 | 1.7725 / 49.6 | element 6 |
| 11 | -30.243 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.43102 | -1.468E-04 | 2.4434E-06 | -7.7106E-08 | -2.1967E-10 | 0 |
| 4 | -0.080506 | 7.5166E-05 | 4.9071E-06 | -7.313E-08 | 0 | 0 |
| 7 | -0.020847 | 7.6625E-05 | 3.8347E-06 | -6.081E-08 | -1.5587E-08 | 6.9708E-10 |
| 8 | 48.535 | 1.755E-04 | 3.327E-06 | -2.1022E-07 | 3.5096E-09 | -2.0421E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.76 | mm | 0.091 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 3.6 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 35.24 | mm | 0.141 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 58.47 | mm | 0.234 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 36.64 | mm | 0.147 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Added after a second look at the text: the aspheric terms that the first reading had lost (surface
  3: A6, A8, A10). With them the light on the axis is less sharp than without (rms radius 0.016 mm
  at the short and 0.066 mm at the long position). A misprint is possible, but none could be proven,
  so the terms stand as printed.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Surfaces 7 and 8: the patent labels the terms A4, A2, A3, A4, A12, but prints their powers 4, 6,
  8, 10 and 12 beside them. The powers are used.
- **Doubtful values:** a ray tracer gives other values than these: `bf_3` (calculated 34.5649). The
  patent means something else, or the number was misread.
