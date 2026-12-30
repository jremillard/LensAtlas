# Zoom lens, 13 elements, 1 to 33.014 mm, f/3.44 to 7.19

- lens: US10754130B2/example-3
- source: US10754130B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 33.014
- f_number: 3.44 to 7.19
- half_field_deg: 44.51 to 1.62
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and method for
manufacturing the zoom lens". It has 13 elements and 6 aspheric surfaces. The focal length is 1 to
33.014 mm at f/3.44 to 7.19, with a half field of 44.51 to 1.62 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d21 | d23 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 3.4429 | 44.5055 | 0.16591 | 6.31044 | 0.35369 | 2.40383 | 0.201492 |
| 2 | 5.91986 | 5.55406 | 8.82866 | 5.18302 | 1.76185 | 3.42225 | 1.80081 | 0.201543 |
| 3 | 33.01367 | 7.18618 | 1.62101 | 9.42391 | 0.40293 | 3.43503 | 3.34136 | 0.201522 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.27752 | 0.22516 | 1.85026 / 32.35 | element 1 |
| 2 | 8.24227 | 0.85326 | 1.497 / 81.73 | element 2 |
| 3 | -68.02316 | 0.0237 | air |  |
| 4 | 8.4169 | 0.62809 | 1.603 / 65.44 | element 3 |
| 5 | 69.25706 | d5 | air |  |
| 6 | 114.76917 | 0.11851 | 1.79063 / 45.01 | element 4, asphere |
| 7 | 1.54607 | 0.93384 | air | asphere |
| 8 | -3.62291 | 0.11851 | 1.83481 / 42.73 | element 5 |
| 9 | 43.32976 | 0.0237 | air |  |
| 10 | 3.86387 | 0.51581 | 1.92286 / 20.87 | element 6 |
| 11 | -6.04005 | 0.09955 | air |  |
| 12 | -3.37816 | 0.11851 | 1.7859 / 44.17 | element 7 |
| 13 | 22.40315 | d13 | air |  |
| 14 | infinity | 0.16591 | air | stop |
| 15 | 1.61841 | 0.60377 | 1.618806 / 63.85 | element 8, asphere |
| 16 | -6.20745 | 0.0237 | air | asphere |
| 17 | 2.99653 | 0.45033 | 1.497 / 81.73 | element 9 |
| 18 | -5.12171 | 0.09481 | 1.881003 / 40.14 | element 10 |
| 19 | 1.40762 | 0.07848 | air |  |
| 20 | 2.14473 | 0.46265 | 1.497 / 81.73 | element 11 |
| 21 | -4.2726 | d21 | air |  |
| 22 | 4.35903 | 0.16591 | 1.497103 / 81.56 | element 12 |
| 23 | 1.73554 | d23 | air | asphere |
| 24 | 2.84164 | 0.47926 | 1.5311 / 56.14 | element 13, asphere |
| 25 | -29.19401 | 0.14221 | air |  |
| 26 | infinity | 0.16828 | 1.5168 / 63.88 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 7.89275E-03 | -3.01708E-03 | 6.36519E-04 | -6.97691E-05 |
| 7 | 0 | 3.30991E-03 | 0 | 0 | 0 |
| 15 | -0.3439 | -7.38987E-03 | -1.50897E-04 | 0 | 0 |
| 16 | 0 | 1.53603E-02 | -2.27791E-03 | 4.59659E-04 | 0 |
| 23 | 0 | -2.72857E-03 | 1.25833E-02 | -9.303E-03 | 0 |
| 24 | -0.6749 | -3.57076E-03 | 1.95051E-02 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.20146 | mm | 0.006 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 5.91986 | mm | 0.0237 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.20146 | mm | 0.006 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 33.01367 | mm | 0.132 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.20146 | mm | 0.0165 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
