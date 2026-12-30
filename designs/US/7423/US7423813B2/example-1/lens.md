# Zoom lens, 7 elements, 6.77 to 19.78 mm, f/3.15 to 5.9

- lens: US7423813B2/example-1
- source: US7423813B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.77 to 19.78
- f_number: 3.15 to 5.9
- half_field_deg: 3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
including the same". It has 7 elements and 4 aspheric surfaces. The focal length is 6.77 to 19.78 mm
at f/3.15 to 5.9, with a half field of 3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d6 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 6.77 | 3.15 | 3 | 1.43 | 9.8 | 7.1 | 0.99 |
| 2 | 11.62 | 4.18 | not given | 1.6 | 3.9 | 7.42 | 3.6 |
| 3 | 19.78 | 5.9 | not given | 1.98 | 0.54 | 7.72 | 8.07 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.791 | 2 | 1.497 / 81.54 | element 1 |
| 2 | -79.329 | d2 | air |  |
| 3 | -27.447 | 1 | 1.883 / 40.76 | element 2 |
| 4 | 6.354 | 2 | air | asphere |
| 5 | 12.933 | 1.28 | 1.92286 / 20.88 | element 3 |
| 6 | 56.865 | d6 | air |  |
| 7 | infinity | 0 | air | stop |
| 8 | 5.673 | 1.66 | 1.497 / 81.54 | element 4, asphere |
| 9 | -96.181 | 0.1 | air |  |
| 10 | 13.906 | 0.5 | 2.00069 / 25.46 | element 5 |
| 11 | 6.516 | 1.92 | 1.52249 / 59.84 | element 6 |
| 12 | -14.038 | d12 | air |  |
| 13 | -11.085 | 1 | 1.6935 / 53.21 | element 7, asphere |
| 14 | 56.661 | d14 | air | asphere |
| 15 | infinity | 0.86 | 1.53996 / 59.45 |  |
| 16 | infinity | 0.27 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -4.0435E-04 | -7.3924E-06 | 1.68022E-07 | -2.57246E-08 |
| 8 | 0 | -8.82642E-04 | -2.38183E-05 | 1.33282E-06 | 0 |
| 13 | -79.924 | -1.7318E-02 | 1.99882E-03 | -3.04575E-04 | 1.82465E-05 |
| 14 | 0 | -8.50397E-03 | 7.36188E-04 | -7.27057E-05 | 3.35198E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.77 | mm | 0.0271 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 11.62 | mm | 0.0465 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 19.78 | mm | 0.0791 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
