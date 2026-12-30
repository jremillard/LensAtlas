# Zoom lens, 16 elements, 33.614 to 64.073 mm, f/2

- lens: US11846764B2/example-6
- source: US11846764B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 33.614 to 64.073
- f_number: 2
- half_field_deg: 22.9 to 12.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by KONICA MINOLTA, INC. from the patent "Zoom lens, imaging optical device, and digital
apparatus". It has 16 elements and 2 aspheric surfaces. The focal length is 33.614 to 64.073 mm at
f/2, with a half field of 22.9 to 12.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 13 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d7 | d10 | d21 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 33.614 | 2 | 22.901 | 2.112 | 17.522 | 29.2 | 3.543 | 17.708 |
| 2 | 45.952 | 2 | 17.172 | 21.525 | 10.32 | 15.578 | 5.381 | 17.28 |
| 3 | 64.073 | 2 | 12.496 | 36.529 | 4.401 | 1.745 | 6.828 | 20.582 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 104.086 | 9.346 | 1.62041 / 60.34 | element 1 |
| 2 | -1693.448 | d2 | air |  |
| 3 | 2111.147 | 2.101 | 1.744 / 44.79 | element 2 |
| 4 | 35.047 | 10.022 | air |  |
| 5 | -169.569 | 1.851 | 1.68893 / 31.16 | element 3 |
| 6 | 35.546 | 5.457 | 2.001 / 29.13 | element 4 |
| 7 | 108.511 | d7 | air |  |
| 8 | 1000.462 | 1.851 | 1.48749 / 70.44 | element 5 |
| 9 | 53.365 | 5.146 | 1.84666 / 23.78 | element 6 |
| 10 | -1791.416 | d10 | air |  |
| 11 | 217.282 | 4.583 | 1.58313 / 59.46 | element 7, asphere |
| 12 | -89.438 | 4.054 | air | asphere |
| 13 | infinity | 5.568 | air | stop |
| 14 | -70.15 | 1.969 | 1.68893 / 31.16 | element 8 |
| 15 | 124.707 | 7.654 | 1.497 / 81.61 | element 9 |
| 16 | -64.074 | 0.197 | air |  |
| 17 | 184.397 | 7.095 | 1.59282 / 68.62 | element 10 |
| 18 | -62.571 | 0.197 | air |  |
| 19 | 168.047 | 1.969 | 1.68893 / 31.16 | element 11 |
| 20 | 32.579 | 12.419 | 1.59282 / 68.62 | element 12 |
| 21 | -69.651 | d21 | air |  |
| 22 | 952.736 | 3.421 | 1.84666 / 23.78 | element 13 |
| 23 | -68.791 | 1.195 | 1.68893 / 31.16 | element 14 |
| 24 | 28.192 | d24 | air |  |
| 25 | 48.893 | 6.964 | 2.001 / 29.13 | element 15 |
| 26 | -63.709 | 2.284 | air |  |
| 27 | -54.418 | 1.576 | 1.72825 / 28.32 | element 16 |
| 28 | 83.512 | 22.823 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -3.5975E-06 | 1.6347E-09 | -4.1326E-14 | -1.8335E-15 |
| 12 | 0 | 2.3178E-06 | 3.2314E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 33.614 | mm | 0.134 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 22.823 | mm | 0.0913 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 45.952 | mm | 0.184 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 22.823 | mm | 0.0913 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 64.073 | mm | 0.256 | printed | lens table of Example 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 22.823 | mm | 0.0913 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
