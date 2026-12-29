# Zoom lens, 6 elements, 36.5 to 110.02 mm, f/3.9 to 11.8

- lens: US6404562B1/example-1-lens-table-6
- source: US6404562B1
- example: Example 1 lens table 6, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.5 to 110.02
- f_number: 3.9 to 11.8
- half_field_deg: 30 to 11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Corporation from the patent "Zoom lens". It has 6 elements and 5 aspheric
surfaces. The focal length is 36.5 to 110.02 mm at f/3.9 to 11.8, with a half field of 30 to 11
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

| position | focal length | F-number | half field (deg) | d8 | d12 |
|---|---|---|---|---|---|
| 1 | 36.5 | 3.9 | 30 | 16.9 | 6.23696 |
| 2 | 60.8 | not given | not given | 8.71 | 29.281846 |
| 3 | 110.02 | 11.8 | 11 | 3.2 | 76.013791 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 617.712 | 2.5 | 1.525 / 56 | element 1, asphere |
| 2 | -67.789 | 0.8 | air |  |
| 3 | -25.927 | 1.6 | 1.583 / 30 | element 2 |
| 4 | 3080.943 | 4.38 | air | asphere |
| 5 | 88.877 | 2 | 1.525 / 56 | element 3, asphere |
| 6 | -79.351 | 0.5 | air |  |
| 7 | 868.646 | 4.04 | 1.51823 / 59 | element 4 |
| 8 | -15.731 | d8 | air |  |
| 9 | -82.342 | 2.2 | 1.525 / 56 | element 5, asphere |
| 10 | -83.781 | 6.7 | air | asphere |
| 11 | -11.2 | 1.5 | 1.713 / 53.9 | element 6 |
| 12 | -28.36 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 2834.2 | -3.34E-05 | 5.7291E-08 | 1.6163E-09 | -1.0465E-11 |
| 4 | 0 | 1.5748E-05 | 6.9817E-07 | -2.9765E-10 | 3.2969E-11 |
| 5 | -44.205 | -2.1628E-05 | 4.1061E-07 | -1.4205E-08 | 1.9793E-10 |
| 9 | 4.056 | 1.1554E-04 | 9.2151E-07 | -8.6869E-09 | 8.9755E-11 |
| 10 | 343.06 | -1.569E-05 | 1.9788E-06 | -2.3551E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.5 | mm | 0.146 | printed | lens table of Example 1 lens table 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.24 | mm | 0.025 | printed | lens table of Example 1 lens table 6 in text.md |
| f_2 | focal length | position 2 | 60.8 | mm | 0.243 | printed | lens table of Example 1 lens table 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 6.24 | mm | 0.0304 | printed | lens table of Example 1 lens table 6 in text.md |
| f_3 | focal length | position 3 | 110.02 | mm | 0.44 | printed | lens table of Example 1 lens table 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 6.24 | mm | 0.055 | printed | lens table of Example 1 lens table 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 29.2818),
  `bf_3` (calculated 76.0138). The patent means something else, or the number was misread.
