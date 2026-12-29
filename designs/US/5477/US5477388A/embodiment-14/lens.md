# Wide-angle lens, 11 elements, 100 mm, f/3.5

- lens: US5477388A/embodiment-14
- source: US5477388A
- example: Embodiment 14, in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 55
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Nikon corporation from the patent "Inverse telescopic wide angle lens". It has
11 elements and one aspheric surface. The focal length is 100 mm at f/3.5, with a half field of 55
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 55.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 320.261 | 9.804 | 1.77279 / 49.5 | element 1 |
| 2 | 73.529 | 63.331 | air | asphere |
| 3 | 281.045 | 25.393 | 1.80411 / 46.5 | element 2 |
| 4 | 84.479 | 103.555 | 1.60342 / 38 | element 3 |
| 5 | -92.924 | 13.072 | 1.6968 / 55.6 | element 4 |
| 6 | -2241.584 | 0.654 | air |  |
| 7 | 220.832 | 36.601 | 1.60342 / 38 | element 5 |
| 8 | -466.738 | 13.072 | air |  |
| 9 | 1289.284 | 27.451 | 1.60342 / 38 | element 6 |
| 10 | -67.218 | 15.686 | 1.77279 / 49.5 | element 7 |
| 11 | -280.933 | 13.072 | air |  |
| 12 | -1293.096 | 19.551 | 1.57501 / 41.4 | element 8 |
| 13 | -71.895 | 9.804 | 1.80518 / 25.3 | element 9 |
| 14 | 494.693 | 9.15 | air |  |
| 15 | -236.968 | 20.915 | 1.58913 / 61.1 | element 10 |
| 16 | -90.196 | 0.654 | air |  |
| 17 | 1669.346 | 23.529 | 1.56384 / 60.7 | element 11 |
| 18 | -162.792 | 248.439 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 2 | -0.688 | 3.4757E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Asphere: the shape of surface 2 is told in the text.
- Stop: the text puts the diaphragm between the front and the rear lens group. The lens table does
  not mark the place.
