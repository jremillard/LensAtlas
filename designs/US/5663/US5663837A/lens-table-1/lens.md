# Camera lens, 5 elements, 39 mm, f/4.1

- lens: US5663837A/lens-table-1
- source: US5663837A
- example: Lens table 1, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 39
- f_number: 4.1
- half_field_deg: 25.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Lens system". It has 5 elements and 3 aspheric
surfaces. The focal length is 39 mm at f/4.1, with a half field of 25.6 degrees.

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
- Half field: 25.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.599 | 2.45 | 1.58518 / 30.2 | element 1, asphere |
| 2 | 12.503 | 1.2 | air | asphere |
| 3 | 158.198 | 2.3 | 1.6727 / 32.2 | element 2 |
| 4 | 20.606 | 1.7 | air |  |
| 5 | 24.337 | 3.4 | 1.5168 / 64.1 | element 3 |
| 6 | -11.353 | 2.2 | air |  |
| 7 | infinity | 11.65 | air | stop |
| 8 | -24.65 | 2.3 | 1.58518 / 30.2 | element 4, asphere |
| 9 | -16.799 | 4.1 | air |  |
| 10 | -10.402 | 1.5 | 1.77279 / 49.5 | element 5 |
| 11 | -31.885 | 11.148631 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.9568 | -1.041E-04 | -2.961E-06 | -4.347E-08 | 4.559E-10 |
| 2 | 0 | -8.133E-05 | -3.151E-06 | -4.498E-08 | 1.079E-09 |
| 8 | 0 | 4.625E-05 | 1.689E-07 | 4.595E-09 | -1.134E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 39 | mm | 0.156 | printed | lens table of Lens table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 7 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
