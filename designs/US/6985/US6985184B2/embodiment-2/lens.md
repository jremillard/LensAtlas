# Camera lens, 5 elements, 1 mm, f/5.6

- lens: US6985184B2/embodiment-2
- source: US6985184B2
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 5.6
- half_field_deg: 27
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Electronic camera". It has 5 elements and 4
aspheric surfaces. The focal length is 1 mm at f/5.6, with a half field of 27 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.3172 | 0.347 | 1.92286 / 21.3 | element 1 |
| 2 | 1.3758 | 0.3019 | air |  |
| 3 | -0.5444 | 0.2384 | 1.50848 / 56.4 | element 2, asphere |
| 4 | -0.5631 | 0.2293 | air | asphere |
| 5 | infinity | 0.2293 | air | stop |
| 6 | -1.9866 | 0.5191 | 1.6516 / 58.5 | element 3 |
| 7 | -0.535 | 0.0306 | air |  |
| 8 | 1.0153 | 0.1834 | 1.50848 / 56.4 | element 4, asphere |
| 9 | 0.8369 | 0.5564 | air | asphere |
| 10 | infinity | 0.1987 | 1.5168 / 64.2 | element 5 |
| 11 | -4.5861 | 0.000968 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0.9583 | 4.2589E+00 | -1.3839E-02 | 2.9167E+01 | -4.9631E+01 |
| 4 | -1.7064 | 2.6072E+00 | 1.4847E-01 | -1.4001E+02 | 7.4866E+01 |
| 8 | -4.8076 | 9.8739E-01 | -1.4064E+01 | -1.1646E+01 | 1.6638E+01 |
| 9 | -4.023 | 2.6965E+00 | -2.1772E+01 | 1.9202E+01 | 7.9036E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
