# Zoom lens, 5 elements, 28.84 to 82.59 mm, f/4.1 to 9

- lens: US5691851A/example-37
- source: US5691851A
- example: Example 37, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.84 to 82.59
- f_number: 4.1 to 9
- half_field_deg: 36.9 to 14.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 5 elements and 3 aspheric
surfaces. The focal length is 28.84 to 82.59 mm at f/4.1 to 9, with a half field of 36.9 to 14.7
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d4 | d7 | d9 | d11 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.84 | 4.1 | 36.9 | 8 | 1.69 | 0.67 | 17.33 | 6.687116 |
| 2 | 48.81 | not given | not given | 15.93 | 6.52 | 6.31 | 0.53 | 42.198547 |
| 3 | 82.59 | 9 | 14.7 | 0.8 | 6.97 | 9.53 | 0.93 | 64.765958 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -91.64 | 1.3 | 1.497 / 81.6 | element 1 |
| 2 | 32.58 | d2 | air |  |
| 3 | 13.99 | 2.5 | 1.618 / 63.4 | element 2 |
| 4 | 149.34 | d4 | air |  |
| 5 | infinity | 4.05 | air | stop |
| 6 | -20.75 | 2.8 | 1.80518 / 25.4 | element 3, asphere |
| 7 | -128 | d7 | air |  |
| 8 | -3864.74 | 4.5 | 1.7725 / 49.6 | element 4 |
| 9 | -16.22 | d9 | air | asphere |
| 10 | -19.92 | 1.8 | 1.65844 / 50.9 | element 5, asphere |
| 11 | -148.2 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 5.916 | -2.317E-05 | 1.248E-07 | -1.129E-08 |
| 9 | -1.654 | -4.728E-05 | 3.065E-09 | 2.003E-10 |
| 10 | 0.6679 | 4.738E-06 | 9.728E-08 | 1.586E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.84 | mm | 0.115 | printed | lens table of Example 37 in text.md |
| f_2 | focal length | position 2 | 48.81 | mm | 0.195 | printed | lens table of Example 37 in text.md |
| f_3 | focal length | position 3 | 82.59 | mm | 0.33 | printed | lens table of Example 37 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Asphere: printed for surfaces 6, 9 and 10. The spots are much smaller if the coefficients of
  surfaces 9 and 10 are exchanged, so the patent probably mixed them up. They stand here as printed.
- **Corrected misprint:** the aspheric term A8 of surface 9 is 2.003E-10, not 2.003E-08; the power
  of ten is wrong in the patent. Traced with TrueRay, the light spots from the middle to the edge of
  the field are now at position 1 12, 18, 28, 33; at position 2 503; at position 3 4.5, 9.7, 17, 46
  micrometers (rms radius); with the printed value they are 15, 239, 713, 271006; 1175; 38, 1042,
  3363, 33279. No other single wrong digit, sign or power of ten in the table does as well, and the
  printed focal lengths don't depend on this value.
