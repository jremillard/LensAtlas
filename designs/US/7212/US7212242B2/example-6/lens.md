# Zoom lens, 4 elements, 5.472 to 16.492 mm, f/2.84 to 4.67

- lens: US7212242B2/example-6
- source: US7212242B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.472 to 16.492
- f_number: 2.84 to 4.67
- half_field_deg: 31.1 to 11.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Electronic image pickup system". It has 4
elements and 8 aspheric surfaces. The focal length is 5.472 to 16.492 mm at f/2.84 to 4.67, with a
half field of 31.1 to 11.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 |
|---|---|---|---|---|---|
| 1 | 5.472 | 2.84 | 31.1 | 19.39 | 8.11 |
| 2 | 9.45 | 3.49 | 19.2 | 9 | 11.3 |
| 3 | 16.492 | 4.67 | 11.4 | 2.9 | 16.96 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 742.482 | 1.2 | 1.883 / 40.76 | element 1, asphere |
| 2 | 5.785 | 1.66 | air | asphere |
| 3 | 7.599 | 1.88 | 1.84666 / 23.78 | element 2, asphere |
| 4 | 16.421 | d4 | air | asphere |
| 5 | infinity | 0.8 | air | stop |
| 6 | 4.194 | 3.18 | 1.497 / 81.54 | element 3, asphere |
| 7 | -20.581 | 0 | air | asphere |
| 8 | 13.506 | 0.8 | 1.84666 / 23.78 | element 4, asphere |
| 9 | 6.472 | d9 | air | asphere |
| 10 | infinity | 1.44 | 1.54771 / 62.84 |  |
| 11 | infinity | 0.8 | air |  |
| 12 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 13 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 9.25825E-04 | -2.08555E-05 | 1.29524E-07 |
| 2 | 0 | -1.75234E-04 | 6.3898E-05 | -2.65816E-06 |
| 3 | 0 | -1.5051E-03 | 3.91584E-05 | -3.01945E-07 |
| 4 | 0 | -1.01332E-03 | 1.61802E-05 | 1.03E-07 |
| 6 | 0 | -7.9842E-04 | -1.86068E-05 | -2.94687E-06 |
| 7 | 0 | 2.17134E-03 | -3.3653E-04 | 2.23456E-05 |
| 8 | 0 | 3.99355E-03 | -2.87967E-04 | 1.70044E-05 |
| 9 | 0 | 5.40085E-03 | -1.35135E-05 | 3.54182E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.472 | mm | 0.0219 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 9.45 | mm | 0.0378 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 16.492 | mm | 0.066 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
