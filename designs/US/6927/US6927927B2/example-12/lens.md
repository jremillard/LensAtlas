# Miniature camera lens, 3 elements, 3.965 mm, f/2.8

- lens: US6927927B2/example-12
- source: US6927927B2
- example: Example 12, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.965
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Minolta Co., Ltd. from the patent "Taking lens system". It has 3 elements
and 6 aspheric surfaces. The focal length is 3.965 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 0.197 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.638 | 1.569 | 1.5834 / 30.23 | element 1, asphere |
| 2 | 3.303 | 0.394 | air | asphere |
| 3 | infinity | 0.2 | air | stop |
| 4 | 4.256 | 2.649 | 1.53048 / 55.72 | element 2, asphere |
| 5 | -1.065 | 0.1 | air | asphere |
| 6 | 19.154 | 0.799 | 1.5834 / 30.23 | element 3, asphere |
| 7 | 1.266 | 1 | air | asphere |
| 8 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 9 | infinity | 0.761833 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.2129E-02 | 3.1044E-03 | -1.1652E-03 | 1.9214E-04 |
| 2 | 0 | 1.0276E-01 | 1.9545E-02 | -7.3712E-03 | 5.5142E-02 |
| 4 | 0 | 4.595E-02 | 4.7759E-03 | 7.9466E-03 | -1.2984E-02 |
| 5 | -0.88909 | 1.2806E-01 | -7.0237E-02 | 2.6286E-02 | -2.7364E-03 |
| 6 | 0 | -8.5336E-02 | 2.5832E-02 | -8.9579E-03 | 6.7422E-04 |
| 7 | -6 | -5.2773E-02 | 1.7861E-02 | -4.6675E-03 | 4.322E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.965 | mm | 0.0159 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
