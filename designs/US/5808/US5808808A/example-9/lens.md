# Wide-angle lens, 4 elements, 21.1 mm, f/2.86

- lens: US5808808A/example-9
- source: US5808808A
- example: Example 9, in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 21.1
- f_number: 2.86
- half_field_deg: 45.71
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Olympus Optical Co., Ltd. from the patent "Wide-angle lens system". It has 4
elements and 4 aspheric surfaces. The focal length is 21.1 mm at f/2.86, with a half field of 45.71
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.71 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.286 | 7.893 | 1.497 / 81.61 | element 1, asphere |
| 2 | 12.2307 | 24.02 | air | asphere |
| 3 | infinity | 0.9 | air | stop |
| 4 | 12.5107 | 8.672 | 1.6516 / 58.52 | element 2 |
| 5 | -9.491 | 1 | 1.62364 / 36.54 | element 3 |
| 6 | -56.0766 | 6.636 | air | asphere |
| 7 | -14.8521 | 8.879 | 1.80518 / 25.43 | element 4, asphere |
| 8 | -32.76 | 12.049735 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.4559E-05 | -5.7885E-08 | 1.1807E-10 | -8.9517E-14 |
| 2 | 0 | 2.2572E-05 | 3.0307E-07 | -5.2885E-09 | 2.5601E-11 |
| 6 | -98.2562 | 2.7067E-05 | 1.5532E-06 | -9.3752E-09 | 1.2544E-10 |
| 7 | 0 | -1.3304E-04 | -2.2163E-06 | 4.9802E-08 | -1.2215E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.1 | mm | 0.0844 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
