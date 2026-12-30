# Zoom lens, 12 elements, 6.9 to 65.6 mm, f/2.88 to 4.6

- lens: US8462441B2/example-1
- source: US8462441B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.9 to 65.6
- f_number: 2.88 to 4.6
- half_field_deg: 29.4 to 3.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens". It has 12 elements and 5
aspheric surfaces. The focal length is 6.9 to 65.6 mm at f/2.88 to 4.6, with a half field of 29.4 to
3.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: behind surface 13, at the distance s13 in the table, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | s13 | d5 | d13 | d18 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.9 | 2.88 | 29.4 | 23.29 | 0.6 | 23.69 | 10.67 | 7.91 | 0.595836 |
| 2 | 21.2 | 3.93 | 10.1 | 10.22 | 13.67 | 10.62 | 4.81 | 13.77 | 0.60464 |
| 3 | 65.6 | 4.6 | 3.2 | 2.2 | 21.69 | 2.6 | 9.95 | 8.63 | 0.564786 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.624 | 1.1 | 1.846 / 23.8 | element 1 |
| 2 | 24.033 | 4.6 | 1.497 / 81.6 | element 2 |
| 3 | -532.076 | 0.2 | air |  |
| 4 | 23.285 | 3.1 | 1.835 / 42.7 | element 3 |
| 5 | 72.709 | d5 | air |  |
| 6 | 50.458 | 0.8 | 1.883 / 40.8 | element 4 |
| 7 | 5.841 | 0.05 | 1.513 / 53.8 | element 5 |
| 8 | 5.503 | 3.09 | air | asphere |
| 9 | -15.246 | 0.6 | 1.835 / 42.7 | element 6 |
| 10 | 92.983 | 0.2 | air |  |
| 11 | 15.745 | 2.05 | 1.805 / 25.4 | element 7 |
| 12 | -15.745 | 0.6 | 1.729 / 54.7 | element 8 |
| 13 | -135.773 | d13 | air |  |
| 14 | 10.341 | 3.09 | 1.583 / 59.5 | element 9, asphere |
| 15 | -19.776 | 3.02 | air | asphere |
| 16 | 16.366 | 1.46 | 1.497 / 81.6 | element 10 |
| 17 | -737.277 | 0.6 | 1.846 / 23.8 | element 11 |
| 18 | 8.924 | d18 | air |  |
| 19 | 12.578 | 2.36 | 1.516 / 64.2 | element 12, asphere |
| 20 | -61.875 | d20 | air | asphere |
| 21 | infinity | 1.6 | 1.516 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -1.4998E-04 | -1.3336E-05 | 3.3487E-07 | -1.7894E-08 |
| 14 | 0 | -1.491E-04 | 1.6548E-06 | -2.1605E-08 | 0 |
| 15 | 0 | 8.2952E-05 | 2.7104E-06 | -4.4326E-08 | 0 |
| 19 | 0 | 8.5816E-05 | 5.9896E-06 | -5.6888E-08 | 0 |
| 20 | 0 | 1.6456E-04 | 8.2568E-06 | -9.7844E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.9 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.594 | mm | 0.006 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 21.2 | mm | 0.0848 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.6 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 65.6 | mm | 0.262 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.613 | mm | 0.0328 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_3` (calculated 0.564786). The
  patent means something else, or the number was misread.
- Stop: the text puts it 0.4 mm in front of surface 14. s13 in the table is d13 less 0.4 mm.
