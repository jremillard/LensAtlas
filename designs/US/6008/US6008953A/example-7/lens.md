# Zoom lens, 6 elements, 29.72 to 84.39 mm, f/4.6 to 10.13

- lens: US6008953A/example-7
- source: US6008953A
- example: Example 7, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.72 to 84.39
- f_number: 4.6 to 10.13
- half_field_deg: 36.05 to 14.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 6 elements and 2 aspheric
surfaces. The focal length is 29.72 to 84.39 mm at f/4.6 to 10.13, with a half field of 36.05 to
14.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d12 |
|---|---|---|---|---|---|
| 1 | 29.72 | 4.6 | 36.05 | 12.94 | 7.415297 |
| 2 | 60.05 | not given | not given | 4.53 | 38.00607 |
| 3 | 84.39 | 10.13 | 14.4 | 2.15 | 62.643955 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -31.131 | 1.88 | 1.882997 / 40.8 | element 1 |
| 2 | 169.917 | 0.38 | air |  |
| 3 | 68.562 | 6.3 | 1.583126 / 59.4 | element 2, asphere |
| 4 | -8.581 | 1.5 | 1.834807 / 42.7 | element 3 |
| 5 | -13.086 | 0.82 | air |  |
| 6 | -26.188 | 3.09 | 1.48749 / 70.2 | element 4 |
| 7 | -11.653 | 0.75 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -64.313 | 3 | 1.72782 / 40.6 | element 5 |
| 10 | -25.223 | 3.97 | air | asphere |
| 11 | -10.932 | 2.13 | 1.804 / 46.6 | element 6 |
| 12 | -119.722 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -2.27917E-04 | -1.23887E-06 | -3.52373E-08 | 2.3911E-10 |
| 10 | 0 | 0 | 2.64322E-07 | -7.84775E-09 | 7.53613E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.72 | mm | 0.119 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 60.05 | mm | 0.24 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 84.39 | mm | 0.338 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
