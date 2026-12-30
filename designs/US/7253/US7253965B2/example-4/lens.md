# Zoom lens, 18 elements, 18.5 to 194.45 mm, f/3.52 to 5.88

- lens: US7253965B2/example-4
- source: US7253965B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 194.45
- f_number: 3.52 to 5.88
- half_field_deg: 38.8 to 4.06
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system with vibration reduction". It has
18 elements and 3 aspheric surfaces. The focal length is 18.5 to 194.45 mm at f/3.52 to 5.88, with a
half field of 38.8 to 4.06 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d24 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.52 | 38.795 | 2.4 | 29.3 | 10 | 38.113999 |
| 2 | 69.55 | 5.08 | 11.115 | 38 | 11 | 3.6 | 66.228871 |
| 3 | 194.45 | 5.88 | 4.06 | 60.56391 | 1.5 | 2 | 78.566955 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 140 | 2 | 1.85026 / 32.35 | element 1 |
| 2 | 66.3969 | 8.7 | 1.49782 / 82.52 | element 2 |
| 3 | -405.83 | 0.1 | air |  |
| 4 | 59.5278 | 6.1 | 1.603 / 65.47 | element 3 |
| 5 | 264.8699 | d5 | air |  |
| 6 | 500 | 0.2 | 1.55389 / 38.09 | element 4, asphere |
| 7 | 300 | 1.2 | 1.816 / 46.63 | element 5 |
| 8 | 15.0345 | 5.9 | air |  |
| 9 | -52.6734 | 1.2 | 1.816 / 46.63 | element 6 |
| 10 | 45.9439 | 0.1 | air |  |
| 11 | 30 | 4.6 | 1.84666 / 23.78 | element 7 |
| 12 | -50.4359 | 1 | air |  |
| 13 | -28.5856 | 1 | 1.755 / 52.32 | element 8 |
| 14 | -185.8275 | d14 | air |  |
| 15 | infinity | 0.5 | air | stop |
| 16 | 34.775 | 3 | 1.64 / 60.09 | element 9 |
| 17 | -37.3372 | 0.1 | air |  |
| 18 | 29.187 | 3.6 | 1.49782 / 82.52 | element 10 |
| 19 | -24.954 | 1 | 1.85026 / 32.35 | element 11 |
| 20 | 197.2081 | 3 | air |  |
| 21 | -43.6102 | 0.05 | 1.55389 / 38.09 | element 12, asphere |
| 22 | -43.6102 | 1 | 1.7725 / 49.61 | element 13 |
| 23 | 25.2115 | 1.8 | 1.80518 / 25.43 | element 14 |
| 24 | 92.1796 | d24 | air |  |
| 25 | 80 | 4 | 1.6779 / 55.34 | element 15, asphere |
| 26 | -32.0531 | 1.5 | air |  |
| 27 | 80 | 3.6 | 1.49782 / 82.52 | element 16 |
| 28 | -40 | 1.4 | 1.834 / 37.17 | element 17 |
| 29 | 46.7003 | 1.8 | air |  |
| 30 | -120 | 2.8 | 1.603 / 65.47 | element 18 |
| 31 | -29.3134 | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.1028E-05 | -3.5625E-08 | 1.0212E-10 | -1.6096E-13 |
| 21 | -0.9163 | 7.6269E-06 | 0 | 0 | 0 |
| 25 | -23.2603 | -1.2441E-05 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.11416 | mm | 0.152 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 69.55 | mm | 0.278 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 66.22937 | mm | 0.265 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 194.45 | mm | 0.778 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 78.56798 | mm | 0.314 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
