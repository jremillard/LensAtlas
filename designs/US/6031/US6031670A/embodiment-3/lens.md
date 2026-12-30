# Camera lens, 2 elements, 3.3 mm, f/1.8

- lens: US6031670A/embodiment-3
- source: US6031670A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.3
- f_number: 1.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Sankyo Seiki Mfg. Co., Ltd. from the patent "Wide-angle lens". It has 2 elements
and 2 aspheric surfaces. The focal length is 3.3 mm at f/1.8.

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
| 1 | 20 | 1 | 1.5168 | element 1 |
| 2 | 3.11 | 8.5 | air |  |
| 3 | 5.16 | 2.5 | 1.5168 | element 2, asphere |
| 4 | -4.64 | 0 | air | asphere |
| 5 | infinity | 6.15 | air | stop |
| 6 | infinity | 0.8 | 1.5168 |  |
| 7 | infinity | -0.007867 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | -1.76816 | 2.20288E-05 | -6.86197E-07 |
| 4 | -2.83668 | -6.15852E-06 | 2.98626E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| f_element1 | focal length of element 1 in air |  | -7.28 | mm | 0.0582 | printed | lens table of Embodiment 3 in text.md |
| f_element2 | focal length of element 2 in air |  | 5.18 | mm | 0.0414 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
