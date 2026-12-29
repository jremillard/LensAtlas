# Zoom lens, 17 elements, 28.979 mm, f/4.88

- lens: US6324018B1/embodiment-11
- source: US6324018B1
- example: Embodiment 11, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.979
- f_number: 4.88
- half_field_deg: 38.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 17 elements and
one aspheric surface. The focal length is 28.979 mm at f/4.88, with a half field of 38.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 103.707 | 2.8 | 1.84666 / 23.78 | element 1 |
| 2 | 61.129 | 8.293 | 1.48749 / 70.23 | element 2 |
| 3 | -309.247 | 0.1 | air |  |
| 4 | 44.186 | 6 | 1.48749 / 70.23 | element 3 |
| 5 | 155.661 | 0.901 | air |  |
| 6 | 206.631 | 1.6 | 1.7725 / 49.6 | element 4 |
| 7 | 17.847 | 5.1 | air |  |
| 8 | -50.115 | 1.3 | 1.7725 / 49.6 | element 5 |
| 9 | 45.347 | 0.1 | air |  |
| 10 | 33.258 | 4.65 | 1.80518 / 25.42 | element 6 |
| 11 | 23.529 | 1 | 1.788 / 47.37 | element 7 |
| 12 | -93.424 | 1.055 | air |  |
| 13 | -33.938 | 1.2 | 1.804 / 46.57 | element 8 |
| 14 | -389.312 | 23.449 | air |  |
| 15 | infinity | 0.65 | air | stop |
| 16 | 60.767 | 4 | 1.497 / 81.54 | element 9 |
| 17 | -43.384 | 0.12 | air |  |
| 18 | 37.872 | 3.8 | 1.48749 / 70.23 | element 10 |
| 19 | -128.796 | 4.367 | air |  |
| 20 | -41.712 | 1.25 | 1.84666 / 23.78 | element 11 |
| 21 | -355.342 | 21.049 | air |  |
| 22 | 102.938 | 4.7 | 1.48749 / 70.23 | element 12 |
| 23 | -50 | 1.2 | 1.57501 / 41.5 | element 13 |
| 24 | -57.088 | 3.36 | air |  |
| 25 | -68.395 | 1.65 | 1.7725 / 49.6 | element 14 |
| 26 | -354.201 | 1.2 | air |  |
| 27 | 50.61 | 3.7 | 1.51823 / 58.9 | element 15 |
| 28 | -868.113 | 0.15 | air |  |
| 29 | 43.388 | 5 | 1.54814 / 45.79 | element 16 |
| 30 | -107.625 | 5.223 | air |  |
| 31 | -218.644 | 1.5 | 1.83481 / 42.72 | element 17, asphere |
| 32 | 45.449 | 39.538064 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 31 | 0 | -1.1729E-05 | 6.7005E-10 | -2.5767E-11 | 9.7483E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.979 | mm | 0.116 | printed | lens table of Embodiment 11 in text.md |
| bf | paraxial focus from the last surface of the table |  | 37.974 | mm | 0.152 | printed | lens table of Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 39.5381). The
  patent means something else, or the number was misread.
- The space after surface 5, 14, 21 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
