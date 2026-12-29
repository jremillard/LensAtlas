# Zoom lens, 8 elements, 5.97 to 20.1 mm, f/2.88 to 5.5

- lens: US6970298B1/example-1
- source: US6970298B1
- example: Example 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.97 to 20.1
- f_number: 2.88 to 5.5
- half_field_deg: 37.3 to 12.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image capture apparatus
having the same". It has 8 elements and 2 aspheric surfaces. The focal length is 5.97 to 20.1 mm at
f/2.88 to 5.5, with a half field of 37.3 to 12.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 5.97 | 2.88 | 37.3 | 24.09 | 4.4 | 5.85 | 0.523442 |
| 2 | 12.9 | not given | not given | 7.62 | 4.27 | 13.99 | 0.536728 |
| 3 | 20.1 | 5.5 | 12.75 | 2.56 | 4.12 | 22.39 | 0.545867 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.157 | 1.7 | 1.853 / 40.9 | element 1 |
| 2 | 10.478 | 2.31 | air | asphere |
| 3 | 62.965 | 1 | 1.882997 / 40.8 | element 2 |
| 4 | 8.497 | 2.64 | air |  |
| 5 | 13.3 | 2.5 | 1.84666 / 23.9 | element 3 |
| 6 | 52.65 | d6 | air |  |
| 7 | infinity | 0.8 | air | stop |
| 8 | 8.233 | 2.6 | 1.51633 / 64.1 | element 4 |
| 9 | -49.857 | 0.43 | air |  |
| 10 | 10.259 | 3.37 | 1.73077 / 40.5 | element 5, asphere |
| 11 | -11.006 | 0.7 | 1.72825 / 28.5 | element 6 |
| 12 | 5.517 | d12 | air |  |
| 13 | 33.423 | 1.3 | 1.48749 / 70.2 | element 7 |
| 14 | -33.423 | d14 | air |  |
| 15 | 23.5 | 1.8 | 1.48749 / 70.2 | element 8 |
| 16 | -45.645 | 1.2 | air |  |
| 17 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.04742 | 2.9047E-05 | -9.00594E-07 | -3.40817E-09 | -3.22499E-11 |
| 10 | -1.03518 | -1.15123E-04 | -3.9001E-06 | -9.83696E-08 | -6.11202E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.97 | mm | 0.0239 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 12.9 | mm | 0.0516 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 20.1 | mm | 0.0804 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
