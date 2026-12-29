# Zoom lens, 5 elements, 36.5 to 67.5 mm, f/5.57 to 10.3

- lens: US6404562B1/example-3
- source: US6404562B1
- example: Example 3, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.5 to 67.5
- f_number: 5.57 to 10.3
- half_field_deg: 30 to 17.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Corporation from the patent "Zoom lens". It has 5 elements and 4 aspheric
surfaces. The focal length is 36.5 to 67.5 mm at f/5.57 to 10.3, with a half field of 30 to 17.7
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
| 1 | 36.5 | 5.57 | 30 | 12.31 | 8.079717 |
| 2 | 49.6 | not given | not given | 7.13 | 21.442771 |
| 3 | 67.5 | 10.3 | 17.7 | 3.3 | 39.71793 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.77 | 2.5 | 1.525 / 56 | element 1, asphere |
| 2 | -48.668 | 0.35 | air |  |
| 3 | -23.858 | 1.5 | 1.583 / 30 | element 2 |
| 4 | 190.892 | 4.2 | air | asphere |
| 5 | 101.042 | 2.5 | 1.51633 / 64.1 | element 3 |
| 6 | -13.799 | d6 | air |  |
| 7 | -63.191 | 2.5 | 1.497 / 56 | element 4, asphere |
| 8 | -64.448 | 6.24 | air | asphere |
| 9 | -9.549 | 1.5 | 1.6968 / 55.5 | element 5 |
| 10 | -20.316 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -99.9238 | 3.80295E-05 | -1.9372E-06 | 0 | -2.32908E-10 |
| 4 | 418.123 | -3.50573E-05 | 2.29666E-06 | -2.55234E-08 | 1.76102E-10 |
| 7 | 52.634 | 9.69222E-05 | 1.24697E-06 | -2.05866E-08 | 3.11881E-10 |
| 8 | -23.4329 | -2.39101E-06 | 3.61704E-07 | -1.52093E-08 | 1.43974E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.5 | mm | 0.146 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.08 | mm | 0.0323 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 49.6 | mm | 0.198 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 8.08 | mm | 0.0323 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 67.5 | mm | 0.27 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 8.08 | mm | 0.0338 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 21.4428),
  `bf_3` (calculated 39.7179). The patent means something else, or the number was misread.
