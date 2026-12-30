# Projection lens, 14 elements, 10.1 mm

- lens: US7184219B2/lens-table-1
- source: US7184219B2
- example: Lens table 1, in text.md
- type: projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 10.1
- f_number: not given
- half_field_deg: 47.3
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Nittoh Kogaku K.K. from the patent "Projection lens system and projector". It
has 14 elements and 2 aspheric surfaces. The focal length is 10.1 mm, with a half field of 47.3
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1100 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 47.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 281.953 | 5.5 | 1.525 / 56.2 | element 1, asphere |
| 2 | 51.339 | 9.3 | air | asphere |
| 3 | 45.011 | 2.6 | 1.67 / 47.2 | element 2 |
| 4 | 16.6 | 12.5 | air |  |
| 5 | -63.658 | 2.1 | 1.743 / 49.4 | element 3 |
| 6 | 22.831 | 15.2 | air |  |
| 7 | 41.789 | 11.2 | 1.673 / 32.1 | element 4 |
| 8 | -22.798 | 2 | 1.847 / 23.8 | element 5 |
| 9 | -41.292 | 13 | air |  |
| 10 | 64.543 | 1.8 | 1.773 / 49.6 | element 6 |
| 11 | 12.224 | 7.5 | 1.62 / 36.3 | element 7 |
| 12 | -138.546 | 3 | air |  |
| 13 | -24.632 | 1.7 | 1.847 / 23.8 | element 8 |
| 14 | -72.509 | 0.4 | air |  |
| 15 | 20.672 | 5.8 | 1.62 / 36.3 | element 9 |
| 16 | -20.672 | 1.8 | 1.834 / 37.2 | element 10 |
| 17 | 24.825 | 4.9 | 1.516 / 64.1 | element 11 |
| 18 | -24.825 | 0.3 | air |  |
| 19 | 62.085 | 1.7 | 1.834 / 37.2 | element 12 |
| 20 | 15.18 | 4.6 | 1.487 / 70.2 | element 13 |
| 21 | -57.341 | 0.3 | air |  |
| 22 | 52.393 | 3 | 1.487 / 70.2 | element 14 |
| 23 | -52.393 | 35.66 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.3644E-05 | -1.0494E-08 | 7.2586E-12 | -2.0652E-15 |
| 2 | 0 | 1.0026E-05 | -2.3509E-09 | -1.2569E-11 | 6.7618E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.1 | mm | 0.051 | printed | lens table of Lens table 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 35.66 | mm | 0.143 | printed | lens table of Lens table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
