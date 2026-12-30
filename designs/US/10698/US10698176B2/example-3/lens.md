# Wide-angle lens, 4 elements, 3.43 mm, f/2.4

- lens: US10698176B2/example-3
- source: US10698176B2
- example: Example 3, in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 3.43
- f_number: 2.4
- half_field_deg: 61.3
- wavelength_um: 0.85
- reading: program

## Description

A wide-angle lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 4 elements and 6
aspheric surfaces. The focal length is 3.43 mm at f/2.4, with a half field of 61.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.85 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.5075 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 61.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28 | 0.389 | 1.5348 / 55.7 | element 1 |
| 2 | 1.971 | 1.435 | air |  |
| 3 | 101.839 | 1.048 | 1.5348 / 55.7 | element 2, asphere |
| 4 | -7.834 | 1.015 | air | asphere |
| 5 | infinity | 0.991 | air | stop |
| 6 | 2.533 | 1.75 | 1.5348 / 55.7 | element 3, asphere |
| 7 | -2.039 | 0.109 | air | asphere |
| 8 | -4.078 | 0.814 | 1.6503 / 21.5 | element 4, asphere |
| 9 | 6.987 | 0.6 | air | asphere |
| 10 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 11 | infinity | 3.612 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -3.292E-02 | -6.212E-03 | 6.366E-04 | -2.551E-04 |
| 4 | -37.85 | -4.559E-02 | 1.281E-03 | 5.121E-04 | -1.314E-04 |
| 6 | 0 | -8.737E-03 | -8.015E-04 | 4.828E-04 | -1.575E-04 |
| 7 | -0.5635 | 1.666E-02 | 5.997E-03 | -2.079E-03 | 2.052E-04 |
| 8 | 0 | -3.981E-02 | 2.222E-02 | -6.237E-03 | 8.093E-04 |
| 9 | 0 | -3.398E-02 | 1.484E-02 | -3.135E-03 | 3.924E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.43 | mm | 0.0137 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
