# Camera lens, 10 elements, 35.863 mm, f/1.45

- lens: US7663816B2/example-2
- source: US7663816B2
- example: Example 2, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35.863
- f_number: 1.45
- half_field_deg: 31.63
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Wide-angle lens and imaging apparatus". It has
10 elements and one aspheric surface. The focal length is 35.863 mm at f/1.45, with a half field of
31.63 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.63 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 368.3548 | 2 | 1.804 / 46.57 | element 1 |
| 2 | 37.5033 | 10.2832 | air |  |
| 3 | -451.8992 | 15.85 | 1.5168 / 64.12 | element 2 |
| 4 | 43.7784 | 9.5 | 1.816 / 46.62 | element 3 |
| 5 | -104.9084 | 7.35193 | air |  |
| 6 | infinity | 0 | air | stop |
| 7 | 43.9953 | 10.3 | 1.882997 / 40.76 | element 4 |
| 8 | -57.8881 | 2 | 1.71736 / 29.52 | element 5 |
| 9 | 68.4103 | 7.8648 | air |  |
| 10 | infinity | 6 | air |  |
| 11 | -29.9403 | 3 | 1.772499 / 49.6 | element 6 |
| 12 | -25.3086 | 2.3 | 1.80518 / 25.43 | element 7 |
| 13 | 140.946 | 2 | air |  |
| 14 | -303.1323 | 2.5 | 1.7433 / 49.32 | element 8, asphere |
| 15 | -1000 | 4 | 1.7481 / 52.28 | element 9 |
| 16 | -55.7918 | 0.1 | air |  |
| 17 | 283.4488 | 7.5 | 1.7481 / 52.28 | element 10 |
| 18 | -31.6703 | 38.029812 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | 372.9935 | -1.039E-05 | -5.4216E-09 | 3.2047E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35.863 | mm | 0.143 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 38.02972 | mm | 0.152 | printed | lens table of Example 2 in text.md |
| ih | image height of the chief ray, magnitude | 31.63 deg | 21.6 | mm | 0.432 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 5, 9 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
