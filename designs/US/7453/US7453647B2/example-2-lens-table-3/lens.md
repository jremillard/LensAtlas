# Zoom lens, 7 elements, 5.85 to 16.5 mm, f/2.72 to 5.05

- lens: US7453647B2/example-2-lens-table-3
- source: US7453647B2
- example: Example 2 lens table 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.85 to 16.5
- f_number: 2.72 to 5.05
- half_field_deg: 32.93 to 11.74
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Commom zoom optical system". It has 7 elements and
2 aspheric surfaces. The focal length is 5.85 to 16.5 mm at f/2.72 to 5.05, with a half field of
32.93 to 11.74 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d19 |
|---|---|---|---|---|---|---|
| 1 | 5.85 | 2.72 | 32.93 | 14.546 | 4.6306 | 1.159476 |
| 2 | 7.51 | 3.09 | 25.54 | 10.6063 | 6.7634 | 1.05612 |
| 3 | 16.5 | 5.05 | 11.745 | 2.8148 | 17.6239 | 0.894594 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.5415 | 1.59 | 1.834 / 37.16 | element 1 |
| 2 | 9.1437 | 2 | air |  |
| 3 | -34.7858 | 1.09 | 1.804 / 46.57 | element 2 |
| 4 | 12.9922 | 1 | air |  |
| 5 | 14.2095 | 2.5 | 1.80518 / 25.42 | element 3 |
| 6 | -65.2003 | d6 | air |  |
| 7 | infinity | 0.4 | air | stop |
| 8 | 11.1099 | 3 | 1.58913 / 61.25 | element 4, asphere |
| 9 | -18.5397 | 0.1 | air |  |
| 10 | 7.2938 | 2.5 | 1.74399 / 44.79 | element 5 |
| 11 | -9.1514 | 1.5 | 1.7215 / 29.23 | element 6 |
| 12 | 4.0867 | 1.14 | air |  |
| 13 | infinity | d13 | air |  |
| 14 | 900.2833 | 2.5 | 1.58913 / 61.25 | element 7 |
| 15 | -8.8221 | 0.6 | air | asphere |
| 16 | infinity | 2.3 | 1.54437 / 70.51 |  |
| 17 | infinity | 0.33 | air |  |
| 18 | infinity | 0.6 | 1.51633 / 64.14 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -1.6716 | -4.722E-05 | -5.3446E-06 | 3.4442E-07 | -7.9591E-09 |
| 15 | -1 | -7.4874E-04 | 1.8052E-05 | -9.0479E-07 | 1.8043E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.85 | mm | 0.0234 | printed | lens table of Example 2 lens table 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.1673 | mm | 0.006 | printed | lens table of Example 2 lens table 3 in text.md |
| f_2 | focal length | position 2 | 7.51 | mm | 0.03 | printed | lens table of Example 2 lens table 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.0641 | mm | 0.006 | printed | lens table of Example 2 lens table 3 in text.md |
| f_3 | focal length | position 3 | 16.5 | mm | 0.066 | printed | lens table of Example 2 lens table 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.9008 | mm | 0.00825 | printed | lens table of Example 2 lens table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 1.15948),
  `bf_2` (calculated 1.05612). The patent means something else, or the number was misread.
