# Zoom lens, 7 elements, 30.72 to 89.08 mm, f/4.9 to 7.5

- lens: US5587840A/example-8
- source: US5587840A
- example: Example 8, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 30.72 to 89.08
- f_number: 4.9 to 7.5
- half_field_deg: 35.15 to 13.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 7 elements and 2 aspheric
surfaces. The focal length is 30.72 to 89.08 mm at f/4.9 to 7.5, with a half field of 35.15 to 13.65
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 30.72 | 4.9 | 35.15 | 0.63 | 2.72 | 11.22 | 6.271065 |
| 2 | 60.38 | not given | not given | 9.12 | 9.15 | 4.78 | 25.952396 |
| 3 | 89.08 | 7.5 | 13.65 | 15.86 | 11.93 | 2.01 | 45.584745 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 112.86 | 2.88 | 1.48749 / 70.2 | element 1 |
| 2 | -112.456 | 0.9 | air |  |
| 3 | -48.688 | 1.25 | 1.846659 / 28.8 | element 2 |
| 4 | 3922.99 | d4 | air |  |
| 5 | 16.449 | 2.51 | 1.575006 / 41.5 | element 3 |
| 6 | 132.325 | 2.6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -14.719 | 1.13 | 1.834 / 37.2 | element 4 |
| 9 | -37.979 | 0.63 | air |  |
| 10 | 151.609 | 2.99 | 1.48749 / 70.2 | element 5 |
| 11 | -41.828 | 0.63 | air |  |
| 12 | 38.122 | 4.9 | 1.583126 / 59.4 | element 6 |
| 13 | -15.675 | d13 | air | asphere |
| 14 | -11.298 | 2.51 | 1.743198 / 49.3 | element 7, asphere |
| 15 | 21159.428 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -3.97648 | -3.67218E-05 | 6.08182E-07 | -4.14338E-09 | 1.37136E-11 |
| 14 | -0.8301 | 4.53482E-05 | 3.02881E-07 | -5.13003E-09 | 1.58105E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.72 | mm | 0.123 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 60.38 | mm | 0.242 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 89.08 | mm | 0.356 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Corrected misprint:** the aspheric term A8 of surface 14 is -5.13003E-09, not 5.13003E-09; the
  sign is wrong in the patent. Traced with TrueRay, the light spots from the middle to the edge of
  the field are now at position 1 16, 9.8, 14, 60; at position 2 71; at position 3 30, 35, 41, 74
  micrometers (rms radius); with the printed value they are 16, 38, 324, 3519; 67; 30, 107, 312,
  1241. No other single wrong digit, sign or power of ten in the table does as well, and the printed
  focal lengths don't depend on this value.
