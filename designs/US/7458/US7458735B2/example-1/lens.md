# Camera lens, 10 elements, 6.454 mm, f/3.77

- lens: US7458735B2/example-1
- source: US7458735B2
- example: Example 1, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.454
- f_number: 3.77
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Minolta Photo Imaging, Inc. from the patent "Image-taking lens unit". It has
10 elements and 5 aspheric surfaces. The focal length is 6.454 mm at f/3.77.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 8 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.305 | 0.8 | 1.76802 / 49.2 | element 1 |
| 2 | 9.113 | 1.67 | air | asphere |
| 3 | infinity | 7.85 | 1.84666 / 23.8 |  |
| 4 | infinity | 0.97 | air |  |
| 5 | -6.963 | 0.6 | 1.48749 / 70.4 | element 2 |
| 6 | 46.119 | 1.28 | 1.84666 / 23.8 | element 3 |
| 7 | -30.828 | 11.069 | air |  |
| 8 | infinity | 0.1 | air | stop |
| 9 | 7.585 | 2.43 | 1.48749 / 70.4 | element 4 |
| 10 | -61.936 | 0 | air |  |
| 11 | 7.627 | 2.41 | 1.7433 / 49.2 | element 5 |
| 12 | -76.996 | 0.7 | 1.84666 / 23.8 | element 6 |
| 13 | 7.372 | 1.096 | air |  |
| 14 | 6.914 | 1.96 | 1.53048 / 55.7 | element 7, asphere |
| 15 | 14.642 | 0.718 | air | asphere |
| 16 | 55.976 | 0.7 | 1.8042 / 46.5 | element 8 |
| 17 | 4.654 | 1.7 | 1.71736 / 29.5 | element 9 |
| 18 | 10.125 | 3.285 | air |  |
| 19 | 12.822 | 2.56 | 1.53048 / 55.7 | element 10, asphere |
| 20 | -19.37 | 0.81 | air | asphere |
| 21 | infinity | 1 | 1.5168 / 64.2 |  |
| 22 | infinity | 1.296469 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.30553E-04 | -8.92741E-07 | 0 | -1.71335E-09 |
| 14 | 0 | -1.03887E-03 | -8.27444E-05 | 0 | 0 |
| 15 | 0 | 9.61382E-04 | -1.00606E-04 | 0 | 0 |
| 19 | 0 | 1.0868E-03 | -6.85269E-06 | 2.96434E-08 | 0 |
| 20 | 0 | 2.62317E-03 | -5.1711E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.454 | mm | 0.0258 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 7, 15, 18 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
