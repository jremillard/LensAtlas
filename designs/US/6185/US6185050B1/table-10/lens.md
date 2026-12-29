# Zoom lens, 7 elements, 21.86 to 55.9 mm, f/5 to 10.09

- lens: US6185050B1/table-10
- source: US6185050B1
- example: Table 10, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 21.86 to 55.9
- f_number: 5 to 10.09
- half_field_deg: 37.87 to 17.01
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Corporation from the patent "Zoom lens having two lens groups". It has 7
elements and 4 aspheric surfaces. The focal length is 21.86 to 55.9 mm at f/5 to 10.09, with a half
field of 37.87 to 17.01 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 21.86 | 5 | 37.865 | 8.52 | 3.783805 |
| 2 | 34.9 | not given | not given | 4.77 | 14.30236 |
| 3 | 55.9 | 10.09 | 17.01 | 2.4 | 31.296165 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -50 | 0.8 | 1.84666 / 23.8 | element 1 |
| 2 | -73.7 | 0.2 | air |  |
| 3 | 31.6 | 1.2 | 1.583 / 30 | element 2, asphere |
| 4 | 52.6 | 2.85 | air | asphere |
| 5 | -25.794 | 0.6 | 1.834 / 37.2 | element 3 |
| 6 | 14.032 | 2.61 | 1.48749 / 70.2 | element 4 |
| 7 | -14.032 | 0.2 | air |  |
| 8 | 39.115 | 2.08 | 1.54072 / 47.2 | element 5 |
| 9 | -9.628 | d9 | air |  |
| 10 | 132 | 1.7 | 1.583 / 30 | element 6, asphere |
| 11 | 122 | 5.37 | air | asphere |
| 12 | -7.72 | 0.8 | 1.7725 / 49.6 | element 7 |
| 13 | -32.083 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 1.65048 | -2.20445E-04 | -8.10618E-06 | 9.5618E-08 | -3.12273E-09 | 0 |
| 4 | 8.01022 | 1.32017E-04 | -6.50464E-06 | 2.63037E-07 | -5.15944E-09 | 0 |
| 10 | -569.095 | 1.55268E-04 | -1.2014E-06 | 2.26858E-07 | -5.54126E-09 | 6.49605E-11 |
| 11 | -3880.48 | 1.80721E-04 | -1.18591E-05 | 5.38049E-07 | -1.15741E-08 | 1.17495E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 21.86 | mm | 0.0874 | printed | lens table of Table 10 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 3.78 | mm | 0.0151 | printed | lens table of Table 10 in text.md |
| f_2 | focal length | position 2 | 34.9 | mm | 0.14 | printed | lens table of Table 10 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 3.78 | mm | 0.0175 | printed | lens table of Table 10 in text.md |
| f_3 | focal length | position 3 | 55.9 | mm | 0.224 | printed | lens table of Table 10 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 3.78 | mm | 0.0279 | printed | lens table of Table 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 14.3024),
  `bf_3` (calculated 31.2962). The patent means something else, or the number was misread.
