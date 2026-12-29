# Zoom lens, 17 elements, 7.272 to 74.699 mm, f/2.8 to 3.5

- lens: US6825989B2/example-17
- source: US6825989B2
- example: Example 17, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.272 to 74.699
- f_number: 2.8 to 3.5
- half_field_deg: 38.44 to 4.09
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens". It has 17 elements and 3 aspheric
surfaces. The focal length is 7.272 to 74.699 mm at f/2.8 to 3.5, with a half field of 38.44 to 4.09
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d18 | d23 | d26 | d31 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 7.27212 | 2.8 | 38.44 | 1.36006 | 52.32231 | 17.20275 | 1.5 | 6.17485 | 2.4 |
| 2 | 23.29915 | 3.5 | 13.06 | 31.23645 | 11.30384 | 8.82296 | 6.6171 | 5.37142 | 6.464 |
| 3 | 74.6994 | 3.5 | 4.09 | 59.54246 | 1.70314 | 1.02608 | 16.48589 | 6.3923 | 3.369 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.5614 | 2.6 | 1.84666 / 23.78 | element 1 |
| 2 | 60.9235 | 0.1 | air |  |
| 3 | 60.9993 | 7.75 | 1.497 / 81.54 | element 2 |
| 4 | 411.318 | 0.2 | air |  |
| 5 | 69.8137 | 5.85 | 1.60311 / 60.64 | element 3 |
| 6 | 273.9185 | d6 | air |  |
| 7 | 326.8029 | 1.8 | 1.816 / 46.62 | element 4 |
| 8 | 18.4614 | 5.8823 | air |  |
| 9 | -86.8945 | 1.1 | 1.734 / 51.47 | element 5 |
| 10 | 32.9914 | 5.221 | air |  |
| 11 | -30.1936 | 1.2 | 1.713 / 53.87 | element 6, asphere |
| 12 | 31110 | 0.15 | air |  |
| 13 | 94.9186 | 6.1767 | 1.69895 / 30.13 | element 7 |
| 14 | -27.0373 | d14 | air |  |
| 15 | -754.3167 | 0.8 | 1.78472 / 25.68 | element 8 |
| 16 | 50.7584 | 2 | 1.68893 / 31.07 | element 9 |
| 17 | 699.9122 | 0.7 | air |  |
| 18 | infinity | d18 | air | stop |
| 19 | 19.3389 | 5.5976 | 1.497 / 81.54 | element 10, asphere |
| 20 | -64.3089 | 0.1774 | air |  |
| 21 | 36.809 | 1.141 | 1.8044 / 39.59 | element 11 |
| 22 | 15.756 | 4.3 | 1.497 / 81.54 | element 12 |
| 23 | 6909.3107 | d23 | air |  |
| 24 | -213.9678 | 0.9 | 1.51633 / 64.14 | element 13 |
| 25 | 11.9504 | 3.6757 | 1.84666 / 23.78 | element 14 |
| 26 | 15.733 | d26 | air |  |
| 27 | 56.9085 | 3.2663 | 1.497 / 81.54 | element 15 |
| 28 | -49.9335 | 0.15 | air | asphere |
| 29 | 48.3454 | 5.3103 | 1.60311 / 60.64 | element 16 |
| 30 | -12.9112 | 0.85 | 1.84666 / 23.78 | element 17 |
| 31 | -36.0617 | d31 | air |  |
| 32 | infinity | 16 | 1.51633 / 64.14 |  |
| 33 | infinity | 1 | air |  |
| 34 | infinity | 2.6 | 1.54771 / 62.84 |  |
| 35 | infinity | 1 | air |  |
| 36 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 37 | infinity | 1.24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | 3.5442E-06 | -1.0145E-08 | 4.1292E-11 |
| 19 | 0 | -2.3122E-05 | -1.0925E-09 | -1.264E-10 |
| 28 | 0 | -2.8818E-06 | -5.4227E-09 | -2.8339E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.27212 | mm | 0.0291 | printed | lens table of Example 17 in text.md |
| f_2 | focal length | position 2 | 23.29915 | mm | 0.0932 | printed | lens table of Example 17 in text.md |
| f_3 | focal length | position 3 | 74.6994 | mm | 0.299 | printed | lens table of Example 17 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
