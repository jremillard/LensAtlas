# Zoom lens, 5 elements, 36.01 to 68.2 mm, f/5.28 to 10

- lens: US6404562B1/example-2
- source: US6404562B1
- example: Example 2, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.01 to 68.2
- f_number: 5.28 to 10
- half_field_deg: 30.1 to 17.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Corporation from the patent "Zoom lens". It has 5 elements and 5 aspheric
surfaces. The focal length is 36.01 to 68.2 mm at f/5.28 to 10, with a half field of 30.1 to 17.7
degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d10 |
|---|---|---|---|---|---|
| 1 | 36.01 | 5.28 | 30.1 | 12.02 | 7.84713 |
| 2 | 50.05 | not given | not given | 6.84 | 21.533461 |
| 3 | 68.2 | 10 | 17.7 | 3.3 | 39.246308 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.543 | 2.3 | 1.497 / 56 | element 1, asphere |
| 2 | 29.724 | 0.5 | air | asphere |
| 3 | 42.874 | 1.5 | 1.583 / 30 | element 2 |
| 4 | 15.582 | 8.41 | air | asphere |
| 5 | 40.583 | 2.2 | 1.48749 / 70.2 | element 3 |
| 6 | -14.031 | d6 | air |  |
| 7 | -110.943 | 2.2 | 1.497 / 56 | element 4, asphere |
| 8 | -112.992 | 6.01 | air | asphere |
| 9 | -9.884 | 1.5 | 1.72 / 50.2 | element 5 |
| 10 | -22.579 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 1.7913 | -8.9498E-05 | -9.3542E-07 | -8.81E-09 | -9.37359E-11 | 0 |
| 2 | 9.0873 | -8.1944E-05 | -1.8885E-06 | 1.0263E-08 | -1.4367E-10 | 0 |
| 4 | 2.663 | 1.944E-06 | 1.3766E-06 | -2.6583E-08 | -7.0074E-11 | 0 |
| 7 | 150.85 | 1.3695E-04 | 1.7691E-06 | -1.7411E-08 | 2.0501E-10 | -2.0516E-13 |
| 8 | -1035.1 | -9.1505E-06 | 2.5656E-06 | -2.458E-08 | 1.4796E-10 | 7.2149E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.01 | mm | 0.144 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.85 | mm | 0.0314 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 50.05 | mm | 0.2 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 7.85 | mm | 0.0314 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 68.2 | mm | 0.273 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 7.85 | mm | 0.0341 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 21.5335),
  `bf_3` (calculated 39.2463). The patent means something else, or the number was misread.
