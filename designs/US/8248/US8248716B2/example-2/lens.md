# Camera lens, 9 elements, 12.284 mm, f/2.84

- lens: US8248716B2/example-2
- source: US8248716B2
- example: Example 2, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.284
- f_number: 2.84
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Imaging Corp. from the patent "Imaging optical system, and imaging
apparatus incorporating the same". It has 9 elements and 4 aspheric surfaces. The focal length is
12.284 mm at f/2.84.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 10 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.391 | 1.3 | 1.58913 / 61.14 | element 1 |
| 2 | 8.7 | 2.563 | air |  |
| 3 | 14.957 | 1.5 | 1.53113 / 55.8 | element 2, asphere |
| 4 | 7.763 | 2.402 | air | asphere |
| 5 | 11.415 | 3.37 | 1.90366 / 31.32 | element 3 |
| 6 | -12810.386 | 1.128 | air |  |
| 7 | -18.543 | 0.7 | 1.84666 / 23.78 | element 4 |
| 8 | -30.437 | 1.869 | 1.48749 / 70.23 | element 5 |
| 9 | -13.512 | 2.056 | air |  |
| 10 | infinity | 2.201 | air | stop |
| 11 | -6.924 | 0.7 | 1.84666 / 23.78 | element 6 |
| 12 | -41.871 | 0.1 | air |  |
| 13 | 115.593 | 4.268 | 1.72916 / 54.68 | element 7 |
| 14 | -10.03 | 0.1 | air |  |
| 15 | -26.464 | 2.25 | 1.53113 / 55.8 | element 8, asphere |
| 16 | -13.646 | 2.17158 | air | asphere |
| 17 | 25.463 | 3.821 | 1.53113 / 55.8 | element 9 |
| 18 | -121.573 | 15.092487 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 1.6516E-04 | -1.8552E-06 | 9.3914E-09 | 0 | 0 |
| 4 | 0 | -3.973E-05 | -5.561E-06 | -1.4707E-08 | -6.1975E-10 | 0 |
| 15 | 0 | -8.424E-05 | 1.1973E-06 | -3.8484E-10 | 0 | 0 |
| 16 | 0 | 5.5262E-05 | 1.9772E-06 | -9.1438E-09 | 4.4737E-10 | -3.7042E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.284 | mm | 0.0491 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 16 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
