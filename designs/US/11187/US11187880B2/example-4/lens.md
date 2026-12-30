# Zoom lens, 17 elements, 13.523 to 31.84 mm, f/2.2

- lens: US11187880B2/example-4
- source: US11187880B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 13.523 to 31.84
- f_number: 2.2
- half_field_deg: 46.4 to 24.04
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta, Inc. from the patent "Zoom lens, image pickup optical device, and
digital apparatus". It has 17 elements and 6 aspheric surfaces. The focal length is 13.523 to 31.84
mm at f/2.2, with a half field of 46.4 to 24.04 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 15 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d9 | d12 | d23 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 13.523 | 2.2 | 46.399 | 0.788 | 23.853 | 22.612 | 3.282 | 4.211 |
| 2 | 20.742 | 2.2 | 34.395 | 17.533 | 10.14 | 10.389 | 10.771 | 5.156 |
| 3 | 31.84 | 2.2 | 24.036 | 32.715 | 1.486 | 3.023 | 19.647 | 10.467 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 102.8 | 6.912 | 1.7433 / 49.22 | element 1 |
| 2 | 206.015 | d2 | air |  |
| 3 | 102.837 | 3.02 | 1.91082 / 35.25 | element 2 |
| 4 | 24.039 | 9.368 | air |  |
| 5 | 53.438 | 2.626 | 1.58313 / 59.38 | element 3, asphere |
| 6 | 25.99 | 11.076 | air | asphere |
| 7 | -45.752 | 1.983 | 1.497 / 81.61 | element 4 |
| 8 | 59.851 | 6.314 | 2.001 / 29.13 | element 5 |
| 9 | -1250.354 | d9 | air |  |
| 10 | 76.209 | 1.851 | 1.48749 / 70.44 | element 6 |
| 11 | 48.642 | 3.952 | 1.84666 / 23.78 | element 7 |
| 12 | 91.135 | d12 | air |  |
| 13 | 157.123 | 3.572 | 1.58313 / 59.38 | element 8, asphere |
| 14 | -176.09 | 3.967 | air | asphere |
| 15 | infinity | 3.393 | air | stop |
| 16 | -228.783 | 2.101 | 1.762 / 40.1 | element 9 |
| 17 | 38.136 | 13.571 | 1.59282 / 68.62 | element 10 |
| 18 | -62.276 | 0.263 | air |  |
| 19 | 82.297 | 13.672 | 1.497 / 81.61 | element 11 |
| 20 | -42.036 | 0.263 | air |  |
| 21 | 61.998 | 2.101 | 1.8061 / 33.27 | element 12 |
| 22 | 22.748 | 12.065 | 1.59282 / 68.62 | element 13 |
| 23 | 235.084 | d23 | air |  |
| 24 | 181.236 | 1.26 | 1.762 / 40.1 | element 14 |
| 25 | 17.349 | 3.832 | 1.84666 / 23.78 | element 15 |
| 26 | 26.272 | d26 | air |  |
| 27 | 28.201 | 10.783 | 1.497 / 81.61 | element 16 |
| 28 | -34.501 | 0.692 | air |  |
| 29 | -94.394 | 1.838 | 1.8086 / 40.42 | element 17, asphere |
| 30 | -3865.509 | 19.851 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | 5.0573E-06 | -4.0151E-08 | 1.1889E-10 | -2.0064E-13 | 1.0081E-16 |
| 6 | 0 | -4.3685E-06 | -6.343E-08 | 1.6916E-10 | -3.7142E-13 | 2.3792E-16 |
| 13 | 0 | -5.5264E-06 | -8.9029E-09 | 2.5309E-11 | -6.7619E-15 | 0 |
| 14 | 0 | 2.6556E-06 | -5.1768E-09 | 2.7037E-11 | 0 | 0 |
| 29 | 0 | -8.154E-06 | -3.3874E-08 | 1.7956E-10 | -5.026E-13 | 0 |
| 30 | 0 | 2.8799E-06 | -3.3871E-08 | 2.0673E-10 | -5.0303E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13.523 | mm | 0.0541 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 19.851 | mm | 0.0794 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 20.742 | mm | 0.083 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 19.851 | mm | 0.0794 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 31.84 | mm | 0.127 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 19.851 | mm | 0.0794 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
