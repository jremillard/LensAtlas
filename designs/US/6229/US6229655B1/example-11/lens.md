# Zoom lens, 6 elements, 5.4 mm, f/2.97

- lens: US6229655B1/example-11
- source: US6229655B1
- example: Example 11, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.4
- f_number: 2.97
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 6 elements and 3
aspheric surfaces. The focal length is 5.4 mm at f/2.97.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -112.214 | 1.2 | 1.63347 / 56.87 | element 1 |
| 2 | 7.682 | 1.473 | air |  |
| 3 | 17.799 | 2.175 | 1.5834 / 30.23 | element 2, asphere |
| 4 | 274.206 | 16.482 | air |  |
| 5 | infinity | 1.5 | air | stop |
| 6 | 5.066 | 2.164 | 1.84746 / 40.25 | element 3 |
| 7 | -15.255 | 0.208 | air |  |
| 8 | -13.752 | 0.8 | 1.7985 / 22.6 | element 4 |
| 9 | 7.64 | 0.352 | air |  |
| 10 | 8.419 | 1.2 | 1.5834 / 30.23 | element 5, asphere |
| 11 | 4.7 | 1 | air |  |
| 12 | 40.534 | 2.262 | 1.51838 / 66.35 | element 6 |
| 13 | -6.756 | 1.131 | air | asphere |
| 14 | infinity | 3.4 | 1.54426 / 69.6 |  |
| 15 | infinity | 2.683382 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 2.4372E-04 | -1.0309E-07 | 8.4837E-08 |
| 10 | 0 | -3.5107E-03 | -1.7279E-04 | -8.0824E-06 |
| 13 | 0 | 1.1613E-04 | -3.4635E-05 | 6.6386E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.4 | mm | 0.051 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
