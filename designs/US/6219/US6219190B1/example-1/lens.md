# Zoom lens, 7 elements, 23.85 to 67.91 mm, f/4.6 to 10.2

- lens: US6219190B1/example-1
- source: US6219190B1
- example: Example 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 23.85 to 67.91
- f_number: 4.6 to 10.2
- half_field_deg: 35.95 to 14.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 7 elements and 3 aspheric
surfaces. The focal length is 23.85 to 67.91 mm at f/4.6 to 10.2, with a half field of 35.95 to 14.3
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d14 |
|---|---|---|---|---|---|
| 1 | 23.85 | 4.6 | 35.95 | 9.34 | 5.984274 |
| 2 | 40.16 | not given | not given | 4.24 | 22.259952 |
| 3 | 67.91 | 10.2 | 14.3 | 1.2 | 49.881499 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -94.596 | 1.63 | 1.847 / 23.8 | element 1 |
| 2 | -42.153 | 0.82 | air |  |
| 3 | -16.441 | 1 | 1.656922 / 57.2 | element 2 |
| 4 | -4436.504 | 0.53 | air | asphere |
| 5 | 2095.759 | 3.79 | 1.496978 / 69 | element 3 |
| 6 | -6.037 | 1 | 1.822592 / 34.5 | element 4 |
| 7 | -9.683 | 0.2 | air |  |
| 8 | -30.316 | 2.27 | 1.501953 / 68.4 | element 5 |
| 9 | -8.749 | 1 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -37.487 | 2.29 | 1.840778 / 24.3 | element 6, asphere |
| 12 | -20.739 | 3.37 | air |  |
| 13 | -8.553 | 1.7 | 1.79659 / 43.7 | element 7 |
| 14 | -65.412 | d14 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 3.55653E-04 | 7.08831E-06 | -1.25702E-07 | 7.9911E-09 |
| 11 | -1 | 7.7E-05 | 3.8496E-07 | 1.2536E-08 | 0 |
| 14 | -1 | -1.302E-05 | -2.1712E-08 | 3.4243E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23.85 | mm | 0.0954 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 40.16 | mm | 0.161 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 67.91 | mm | 0.272 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
