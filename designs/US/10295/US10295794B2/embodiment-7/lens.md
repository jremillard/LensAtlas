# Camera lens, 7 elements, 3.563 mm

- lens: US10295794B2/embodiment-7
- source: US10295794B2
- example: Embodiment 7, in text.md
- type: camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.563
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has 7 elements
and 14 aspheric surfaces. The focal length is 3.563 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.077 | 0.488 | 1.545 / 54.6 | element 1, asphere |
| 2 | 2238.251 | 0.032 | air | asphere |
| 3 | 3.053 | 0.273 | 1.661 / 20.4 | element 2, asphere |
| 4 | 1.837 | 0.365 | air | asphere |
| 5 | 21.22 | 0.238 | 1.64 / 23.5 | element 3, asphere |
| 6 | 34.553 | 0.031 | air | asphere |
| 7 | -14.43 | 0.588 | 1.545 / 54.6 | element 4, asphere |
| 8 | -38.361 | 0.118 | air | asphere |
| 9 | 3.77 | 0.317 | 1.535 / 56.1 | element 5, asphere |
| 10 | 4.865 | 0.141 | air | asphere |
| 11 | 1.984 | 0.97 | 1.535 / 56.1 | element 6, asphere |
| 12 | 7.899 | 0.506 | air | asphere |
| 13 | 2.990298122 | 0.075 | 2.104 / 17 | element 7, asphere |
| 14 | 2.025244135 | 0.201 | air | asphere |
| 15 | infinity | 0.11 | 2.1042 / 17.02 |  |
| 16 | infinity | 0.486 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.1698 | -0.004359 | 0.12127 | -0.49054 | 1.212 | -1.8488 | 0.33496 | -0.039248 |
| 2 | 1100.1 | -0.067493 | 0.31879 | -0.90545 | 2.366 | -4.6784 | 2.2332 | -0.45181 |
| 3 | -24.851 | -0.04865 | 0.35545 | -1.5859 | 5.5063 | -13.111 | 9.8326 | -2.2087 |
| 4 | 0 | -0.13752 | 0.072077 | -0.058742 | 0.25127 | -0.83026 | -0.028763 | 0.096965 |
| 5 | 0 | -0.15793 | -0.033275 | 5.7787E-04 | 0.089153 | -0.29522 | -0.089667 | 0.041418 |
| 6 | 0 | -0.026957 | -0.2345 | 0.50064 | -1.3705 | 3.0816 | -1.7464 | 0.31858 |
| 7 | -85.446 | 0.084882 | -0.11583 | 0.048719 | 0.0014618 | 0.010921 | 0 | 0 |
| 8 | 0 | -0.11019 | 0.035911 | -0.0016754 | 0.0026996 | -0.0058924 | 0 | 0 |
| 9 | 0 | -0.082829 | 0.019802 | -0.0034499 | 0.002849 | -0.0022132 | 0 | 0 |
| 10 | -678.41 | -0.11879 | 0.088284 | -0.075803 | 0.080359 | -0.054392 | -1.5942E-04 | 6.0294E-05 |
| 11 | -35.612 | 0.07806 | -0.31225 | 0.40267 | -0.33899 | 0.1741 | -3.8277E-04 | -8.3156E-06 |
| 12 | 0 | -0.043147 | 0.015644 | -0.017449 | 0.0061643 | -5.4781E-04 | -1.5566E-06 | -1.6084E-07 |
| 13 | -0.67476 | -0.27014 | 0.12571 | -0.038011 | 0.0069931 | -7.9476E-04 | 2.7607E-07 | -5.6229E-09 |
| 14 | -0.68106 | -0.29334 | 0.16267 | -0.076839 | 0.025315 | -0.0053061 | 6.3565E-07 | 3.3969E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.563 | mm | 0.0143 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
