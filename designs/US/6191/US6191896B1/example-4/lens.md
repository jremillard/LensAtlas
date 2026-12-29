# Zoom lens, 7 elements, 4.05 to 11.9 mm, f/2.8 to 5.6

- lens: US6191896B1/example-4
- source: US6191896B1
- example: Example 4, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.05 to 11.9
- f_number: 2.8 to 5.6
- half_field_deg: 38.3 to 15.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 7 elements and one aspheric surface. The focal length is 4.05 to 11.9 mm at f/2.8 to
5.6, with a half field of 38.3 to 15.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.05 | 2.8 | 38.3 | 6.87 | 0.7 | 3.3 | 0.8 | 2.50185 |
| 2 | 7.5 | not given | not given | 2.44 | 1.87 | 2.13 | 4 | 2.502193 |
| 3 | 11.9 | 5.6 | 15.05 | 0.8 | 3.2 | 0.8 | 7.48 | 2.447397 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.762 | 1 | 1.732565 / 51.3 | element 1 |
| 2 | 5.5 | 2.75 | air |  |
| 3 | -239.477 | 1.77 | 1.847 / 23.8 | element 2 |
| 4 | -11.559 | 0.86 | air |  |
| 5 | -10.852 | 1 | 1.874563 / 41.3 | element 3 |
| 6 | 10.557 | d6 | air |  |
| 7 | 15.981 | 1.48 | 1.487 / 70.4 | element 4 |
| 8 | -7.732 | 0.2 | air |  |
| 9 | 4.838 | 1.46 | 1.487 / 70.4 | element 5 |
| 10 | 207.458 | 0.7 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | -9.91 | 1 | 1.766557 / 27.7 | element 6 |
| 13 | 16.192 | d13 | air |  |
| 14 | 5.846 | 1.63 | 1.583126 / 59.4 | element 7 |
| 15 | -319.184 | d15 | air | asphere |
| 16 | infinity | 3 | 1.51633 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 0 | 2.61456E-03 | 7.72134E-05 | -2.06081E-05 | 1.94947E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.05 | mm | 0.0162 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 7.5 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 11.9 | mm | 0.051 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
