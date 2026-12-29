# Zoom lens, 5 elements, 39.1 to 58.2 mm, f/5.4 to 8

- lens: US5386321A/example-3
- source: US5386321A
- example: Example 3, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.1 to 58.2
- f_number: 5.4 to 8
- half_field_deg: 28.9 to 20.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 5 elements and 2
aspheric surfaces. The focal length is 39.1 to 58.2 mm at f/5.4 to 8, with a half field of 28.9 to
20.35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 39.1 | 5.4 | 28.9 | 10.0045 | 10.031652 |
| 2 | 47.7 | 6.6 | 24.35 | 6.1596 | 19.333989 |
| 3 | 58.2 | 8 | 20.35 | 3.0057 | 30.683451 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.503 | 2.07 | 1.49216 / 57.5 | element 1 |
| 2 | 39.2314 | 3.732 | air | asphere |
| 3 | 938.2603 | 1.7 | 1.74077 / 27.79 | element 2 |
| 4 | 37.9237 | 1.157 | air |  |
| 5 | 49.3242 | 5 | 1.55232 / 63.75 | element 3 |
| 6 | -13.2806 | 1 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -36.0739 | 3.299 | 1.49216 / 57.5 | element 4 |
| 9 | -33.9627 | 7.88 | air | asphere |
| 10 | -9.7157 | 1.64 | 1.48749 / 70.2 | element 5 |
| 11 | -31.4655 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 6.0007 | 1.076E-04 | 1.2652E-06 | -1.4009E-08 | 5.2497E-10 |
| 9 | -0.2677 | -6.6357E-05 | 2.2125E-08 | -1.5111E-08 | 8.1772E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.1 | mm | 0.156 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 47.7 | mm | 0.191 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 58.2 | mm | 0.233 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
