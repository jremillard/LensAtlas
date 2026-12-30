# Zoom lens, 14 elements, 7.7 to 494.9 mm, f/3.22 to 6.28

- lens: US10816781B2/example-12
- source: US10816781B2
- example: Example 12, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.7 to 494.9
- f_number: 3.22 to 6.28
- half_field_deg: 46.465 to 0.915
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by NIKON CORPORATION from the patent "Zoom lens, optical apparatus and method for
manufacturing the zoom lens". It has 14 elements and 3 aspheric surfaces. The focal length is 7.7 to
494.9 mm at f/3.22 to 6.28, with a half field of 46.465 to 0.915 degrees. The table gives 3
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

| position | focal length | F-number | half field (deg) | d7 | d13 | d14 | d21 | d23 | d26 | d28 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 7.7 | 3.22 | 46.465 | 1.142 | 47.825 | 19.286 | 9.849 | 4.297 | 12.363 | 2.034219 |
| 2 | 66.1 | 5.08 | 6.88 | 93.043 | 8.383 | 5.941 | 13.311 | 12.205 | 42.32 | 2.043499 |
| 3 | 494.9 | 6.28 | 0.915 | 145.113 | 0.839 | 3.798 | 7.613 | 60.368 | 6.27 | 2.036004 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 244.999 | 3.323 | 1.8348 / 42.7 | element 1 |
| 2 | 108.306 | 11.258 | 1.437 / 95 | element 2 |
| 3 | 1072.209 | 0.449 | air |  |
| 4 | 121.893 | 9.371 | 1.437 / 95 | element 3 |
| 5 | 1373.087 | 0.449 | air |  |
| 6 | 122.768 | 7.437 | 1.497 / 81.6 | element 4 |
| 7 | 471.47 | d7 | air |  |
| 8 | 140.014 | 2.284 | 1.8514 / 40.1 | element 5 |
| 9 | 12.843 | 9.76 | air | asphere |
| 10 | -22.876 | 1.502 | 1.883 / 40.7 | element 6 |
| 11 | -813.948 | 0.441 | air |  |
| 12 | 78.912 | 3.141 | 1.946 / 18 | element 7 |
| 13 | -58.918 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 17.399 | 4.436 | 1.5533 / 71.7 | element 8, asphere |
| 16 | -136.593 | 3.766 | air | asphere |
| 17 | 26.925 | 1.28 | 1.9538 / 32.3 | element 9 |
| 18 | 15.999 | 1.897 | air |  |
| 19 | 33.038 | 0.864 | 1.9538 / 32.3 | element 10 |
| 20 | 22.735 | 3.659 | 1.497 / 81.7 | element 11 |
| 21 | -52.794 | d21 | air |  |
| 22 | 332.698 | 1.272 | 1.4875 / 70.3 | element 12 |
| 23 | 50.549 | d23 | air |  |
| 24 | 40.201 | 4.6 | 1.4875 / 70.3 | element 13 |
| 25 | -38.619 | 1.687 | 2.001 / 29.1 | element 14 |
| 26 | -59.486 | d26 | air |  |
| 27 | infinity | 1.512 | 1.5168 / 63.9 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0.1197 | -1.82E-05 | -3.63E-07 | 4.88E-09 | -3.46E-11 |
| 15 | -0.4028 | -8.98E-06 | 0 | 0 | 0 |
| 16 | 0 | 6.74E-06 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.7 | mm | 0.05 | printed | lens table of Example 12 in text.md |
| f_2 | focal length | position 2 | 66.1 | mm | 0.264 | printed | lens table of Example 12 in text.md |
| f_3 | focal length | position 3 | 494.9 | mm | 1.98 | printed | lens table of Example 12 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.03 | mm | 0.051 | printed | lens table of Example 12 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.03 | mm | 0.051 | printed | lens table of Example 12 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.03 | mm | 0.051 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
