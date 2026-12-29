# Zoom lens, 8 elements, 29.039 to 120.845 mm, f/4.96 to 15.45

- lens: US6906869B2/example-12
- source: US6906869B2
- example: Example 12, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.039 to 120.845
- f_number: 4.96 to 15.45
- half_field_deg: 36.76 to 10.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom optical system and camera comprising the
same". It has 8 elements and 2 aspheric surfaces. The focal length is 29.039 to 120.845 mm at f/4.96
to 15.45, with a half field of 36.76 to 10.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d16 |
|---|---|---|---|---|---|
| 1 | 29.039 | 4.96 | 36.76 | 13.28 | 6.774464 |
| 2 | 59.482 | 8.76 | 20.22 | 5 | 36.655384 |
| 3 | 120.845 | 15.45 | 10.2 | 0.99 | 96.934232 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -19.859 | 1.6 | 1.804 / 46.57 | element 1 |
| 2 | 312.909 | 0.2 | air |  |
| 3 | 32.995 | 2 | 1.58423 / 30.5 | element 2 |
| 4 | 74.21 | 0.99 | air | asphere |
| 5 | -92.564 | 1.2 | 1.804 / 46.57 | element 3 |
| 6 | 33.249 | 3.75 | 1.48749 / 70.23 | element 4 |
| 7 | -18.216 | 0.2 | air |  |
| 8 | 25.563 | 5.08 | 1.497 / 81.54 | element 5 |
| 9 | -15.464 | 1 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -41.395 | 2 | 1.58423 / 30.5 | element 6, asphere |
| 12 | -35.088 | 0.2 | air |  |
| 13 | -136.686 | 2.3 | 1.54072 / 47.23 | element 7 |
| 14 | -37.701 | 4.29 | air |  |
| 15 | -10.5 | 1.6 | 1.741 / 52.64 | element 8 |
| 16 | -95.688 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -6.966 | 1.40718E-04 | 6.67089E-07 | 1.02577E-08 | -1.44753E-10 |
| 11 | -60.073 | -4.22058E-05 | 1.39433E-06 | -1.11409E-08 | 7.73288E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.039 | mm | 0.116 | printed | lens table of Example 12 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.77 | mm | 0.0271 | printed | lens table of Example 12 in text.md |
| f_2 | focal length | position 2 | 59.482 | mm | 0.238 | printed | lens table of Example 12 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 36.63 | mm | 0.147 | printed | lens table of Example 12 in text.md |
| f_3 | focal length | position 3 | 120.845 | mm | 0.483 | printed | lens table of Example 12 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 96.81 | mm | 0.387 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
