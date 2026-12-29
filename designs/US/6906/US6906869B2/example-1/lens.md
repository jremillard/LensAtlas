# Zoom lens, 8 elements, 28.995 to 106.317 mm, f/5.79 to 13.6

- lens: US6906869B2/example-1
- source: US6906869B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.995 to 106.317
- f_number: 5.79 to 13.6
- half_field_deg: 36.55 to 11.56
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom optical system and camera comprising the
same". It has 8 elements and 3 aspheric surfaces. The focal length is 28.995 to 106.317 mm at f/5.79
to 13.6, with a half field of 36.55 to 11.56 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 28.995 | 5.79 | 36.55 | 13.05 | 6.660879 |
| 2 | 55.479 | 8.5 | 21.475 | 5.5 | 32.443022 |
| 3 | 106.317 | 13.6 | 11.56 | 1.55 | 81.874127 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.646 | 1.3 | 1.804 / 46.57 | element 1 |
| 2 | 10.11 | 4.35 | 1.70154 / 41.24 | element 2 |
| 3 | -145.412 | 0.2 | air |  |
| 4 | 15.725 | 1.3 | 1.69895 / 30.13 | element 3 |
| 5 | 10.286 | 3.81 | 1.48749 / 70.23 | element 4 |
| 6 | -144.091 | 1.65 | air |  |
| 7 | 23.488 | 3.54 | 1.58313 / 59.46 | element 5, asphere |
| 8 | -22.325 | 0.95 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | -63.369 | 1.77 | 1.52542 / 55.78 | element 6, asphere |
| 11 | -70.086 | 0.6 | air |  |
| 12 | -70.086 | 2.68 | 1.64769 / 33.79 | element 7 |
| 13 | -27.718 | 3.8 | air |  |
| 14 | -10.612 | 1.52 | 1.741 / 52.64 | element 8 |
| 15 | -112.566 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -1.43213E-05 | 3.9475E-09 | 5.98286E-08 | -1.2016E-09 |
| 8 | 0 | 3.98452E-05 | 2.33277E-07 | 5.87436E-08 | -1.4049E-09 |
| 10 | 23.44 | 7.02927E-05 | -4.81427E-12 | 5.7026E-09 | -2.01191E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.995 | mm | 0.116 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.68 | mm | 0.0267 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 55.479 | mm | 0.222 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 32.48 | mm | 0.13 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 106.317 | mm | 0.425 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 82 | mm | 0.328 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
