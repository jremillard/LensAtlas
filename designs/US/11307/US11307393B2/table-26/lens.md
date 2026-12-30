# Zoom lens, 20 elements, 16.4 to 48.6 mm, f/2.9

- lens: US11307393B2/table-26
- source: US11307393B2
- example: Table 26, in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.4 to 48.6
- f_number: 2.9
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH COMPANY, LTD. from the patent "Zoom lens system, interchangeable lens, and
imaging apparatus". It has 20 elements and 3 aspheric surfaces. The focal length is 16.4 to 48.6 mm
at f/2.9, with a half field of 42 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d20 | d25 | d32 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 16.4 | 2.9 | 42 | 1 | 10.133 | 17.453 | 2 | 10.344 | 37.004041 |
| 2 | 28.2 | 2.9 | not given | 13.764 | 7.581 | 7.477 | 6.726 | 5.622 | 47.896888 |
| 3 | 48.6 | 2.9 | not given | 34.142 | 6.947 | 2 | 10.344 | 2 | 60.357299 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2691.58 | 2.4 | 1.94595 / 17.98 | element 1 |
| 2 | 236.756 | 3.54 | 1.804 / 46.53 | element 2 |
| 3 | 5547.365 | 0.15 | air |  |
| 4 | 72.41 | 6.02 | 1.804 / 46.53 | element 3 |
| 5 | 230.547 | d5 | air |  |
| 6 | 95.297 | 0.05 | 1.5164 / 52.2 | element 4, asphere |
| 7 | 64.508 | 1.5 | 1.804 / 46.53 | element 5 |
| 8 | 17.355 | 9.98 | air |  |
| 9 | -50.114 | 1.4 | 1.804 / 46.53 | element 6 |
| 10 | 25.471 | 7.21 | 1.69895 / 30.13 | element 7 |
| 11 | -45.259 | d11 | air |  |
| 12 | -27.255 | 1.4 | 1.6516 / 58.55 | element 8 |
| 13 | 51.605 | 3.55 | 1.90366 / 31.31 | element 9 |
| 14 | -486.016 | d14 | air |  |
| 15 | 37.238 | 5.71 | 1.59522 / 67.73 | element 10 |
| 16 | -56.263 | 1 | air |  |
| 17 | infinity | 0.2 | air | stop |
| 18 | 43.481 | 5.28 | 1.59201 / 67.02 | element 11, asphere |
| 19 | -51.709 | 1.4 | 1.94595 / 17.98 | element 12 |
| 20 | -216.709 | d20 | air |  |
| 21 | -226.901 | 1.4 | 1.90525 / 35.04 | element 13 |
| 22 | 107.748 | 0.91 | air |  |
| 23 | 2425.35 | 1.4 | 1.8919 / 37.13 | element 14 |
| 24 | 26.148 | 3.55 | 1.94595 / 17.98 | element 15 |
| 25 | 89.414 | d25 | air |  |
| 26 | 74.669 | 0.08 | 1.5164 / 52.2 | element 16, asphere |
| 27 | 78.667 | 1.4 | 1.92119 / 23.96 | element 17 |
| 28 | 32.953 | 8.72 | 1.497 / 81.61 | element 18 |
| 29 | -28.987 | 0.15 | air |  |
| 30 | 41.11 | 3.4 | 1.497 / 81.61 | element 19 |
| 31 | 535.828 | 1.4 | 1.90043 / 37.37 | element 20 |
| 32 | 159.099 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.13949E-05 | -1.29877E-08 | 1.78064E-11 | -7.48111E-15 |
| 18 | 0 | -7.64091E-06 | -5.79808E-09 | -2.39943E-11 | 1.32093E-14 |
| 26 | 0 | -8.66387E-06 | -2.62725E-10 | 6.88313E-11 | -1.98047E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.4 | mm | 0.0656 | printed | lens table of Table 26 in text.md |
| f_2 | focal length | position 2 | 28.2 | mm | 0.113 | printed | lens table of Table 26 in text.md |
| f_3 | focal length | position 3 | 48.6 | mm | 0.194 | printed | lens table of Table 26 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
