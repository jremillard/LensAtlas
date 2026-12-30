# Zoom lens, 11 elements, 28.8 to 102.4 mm, f/4.3 to 9

- lens: US5691851A/example-25
- source: US5691851A
- example: Example 25, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 102.4
- f_number: 4.3 to 9
- half_field_deg: 36.9 to 11.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 11 elements and 2 aspheric
surfaces. The focal length is 28.8 to 102.4 mm at f/4.3 to 9, with a half field of 36.9 to 11.95
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d9 | d13 | d15 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 4.3 | 36.9 | 13.1 | 2.5 | 2.53 | 6.39 | 7.218555 |
| 2 | 54.31 | not given | not given | 9.37 | 5.69 | 1.38 | 2.56 | 25.25909 |
| 3 | 102.4 | 9 | 11.95 | 0.79 | 8.93 | 0.76 | 0.78 | 51.40473 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -357.21 | 2.5 | 1.51741 / 52.4 | element 1 |
| 2 | -55.11 | 0.7 | air |  |
| 3 | -36.84 | 1.2 | 1.77249 / 49.6 | element 2 |
| 4 | 32.93 | 2.8 | 1.84666 / 23.8 | element 3 |
| 5 | 400.74 | d5 | air |  |
| 6 | 19.18 | 1 | 1.84666 / 23.8 | element 4 |
| 7 | 12.66 | 3.7 | 1.48749 / 70.2 | element 5 |
| 8 | -31.67 | 0.8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -23.72 | 1 | 1.80518 / 25.4 | element 6, asphere |
| 11 | -48.78 | 0.18 | air |  |
| 12 | -33.17 | 7.3 | 1.65844 / 50.9 | element 7 |
| 13 | -11.89 | d13 | air |  |
| 14 | -19.99 | 2.5 | 1.58312 / 59.4 | element 8, asphere |
| 15 | -15.94 | d15 | air |  |
| 16 | -34.31 | 2.9 | 1.76182 / 26.5 | element 9 |
| 17 | -18.06 | 0.39 | air |  |
| 18 | -26.91 | 1.3 | 1.8348 / 42.7 | element 10 |
| 19 | -140.63 | 4.84 | air |  |
| 20 | -13.09 | 1.5 | 1.71299 / 53.8 | element 11 |
| 21 | 882.45 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 4.6 | -1.07E-04 | -8.17E-07 | -1.35E-08 |
| 14 | 1.27 | 1.56E-05 | 1.44E-07 | 1.18E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Example 25 in text.md |
| f_2 | focal length | position 2 | 54.31 | mm | 0.217 | printed | lens table of Example 25 in text.md |
| f_3 | focal length | position 3 | 102.4 | mm | 0.41 | printed | lens table of Example 25 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 54.0842) and `f_3` (calculated 101.788). The
  patent means something else, or the number was misread.
