# Zoom lens, 13 elements, 6.5 to 30.4 mm, f/3.79 to 5.04

- lens: US7907350B2/example-2
- source: US7907350B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.5 to 30.4
- f_number: 3.79 to 5.04
- half_field_deg: 31.5 to 6.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, imaging apparatus, method for
zooming, and method for vibration reduction". It has 13 elements and 4 aspheric surfaces. The focal
length is 6.5 to 30.4 mm at f/3.79 to 5.04, with a half field of 31.5 to 6.7 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d19 | d22 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.5 | 3.79 | 31.5 | 1.1077 | 13.9645 | 5.4092 | 3.7129 | 1.84496 |
| 2 | 15 | 4.15 | 13.6 | 8.133 | 6.9393 | 2.3834 | 6.7387 | 1.845018 |
| 3 | 30.4 | 5.04 | 6.7 | 13.5434 | 1.5289 | 4.2622 | 4.8599 | 1.84521 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.7063 | 1 | 1.84666 / 23.78 | element 1 |
| 2 | 10.9555 | 2.2 | air |  |
| 3 | infinity | 10.5 | 1.804 / 46.57 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 30.0095 | 2.6 | 1.49782 / 82.56 | element 2 |
| 6 | -17.9811 | 0.1 | air |  |
| 7 | 32.6887 | 1.8 | 1.7433 / 49.32 | element 3, asphere |
| 8 | -61.7001 | d8 | air | asphere |
| 9 | 65.6074 | 0.9 | 1.754999 / 52.32 | element 4 |
| 10 | 8.6545 | 1 | air |  |
| 11 | -8.501 | 0.9 | 1.816 / 46.62 | element 5 |
| 12 | 10.1254 | 1.6046 | 1.84666 / 23.78 | element 6 |
| 13 | -30.5218 | d13 | air |  |
| 14 | infinity | 0.2 | air |  |
| 15 | 8.7161 | 2.2 | 1.58913 / 61.24 | element 7, stop |
| 16 | -24.0449 | 0.1 | air | asphere |
| 17 | 8.5006 | 3.5 | 1.49782 / 82.56 | element 8 |
| 18 | -7.2314 | 0.9 | 1.785896 / 44.2 | element 9 |
| 19 | 7.2248 | d19 | air |  |
| 20 | 10.4319 | 0.9 | 1.785896 / 44.2 | element 10 |
| 21 | 7.6858 | 2.2 | 1.49782 / 82.56 | element 11 |
| 22 | -14.3042 | d22 | air | asphere |
| 23 | -38.9384 | 0.9 | 1.755199 / 27.51 | element 12 |
| 24 | 8.2117 | 2.3 | 1.51633 / 64.14 | element 13 |
| 25 | -25.035 | 2.86 | air |  |
| 26 | infinity | 1.65 | 1.54437 / 70.51 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 5.2256 | -1.2552E-04 | 0 | 0 | -3.3018E-10 |
| 8 | 4.0851 | -1.2398E-04 | 9.3164E-07 | -2.2853E-08 | 0 |
| 16 | -23.1815 | -1.0446E-04 | 0 | 0 | 0 |
| 22 | 11.2318 | 7.5016E-04 | 3.7635E-05 | -2.5009E-06 | 2.0404E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.5 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 15 | mm | 0.06 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 30.4 | mm | 0.122 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
