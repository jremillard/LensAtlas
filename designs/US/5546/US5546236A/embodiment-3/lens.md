# Camera lens, 4 elements, 35 mm, f/2.9

- lens: US5546236A/embodiment-3
- source: US5546236A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35
- f_number: 2.9
- half_field_deg: 31.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Wide-angle photographic lens system". It
has 4 elements and one aspheric surface. The focal length is 35 mm at f/2.9, with a half field of
31.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.296 | 3.5 | 1.804 / 46.57 | element 1 |
| 2 | 31.196 | 2.2 | air |  |
| 3 | -42.732 | 1 | 1.76182 / 26.52 | element 2 |
| 4 | 10.926 | 0.75 | air |  |
| 5 | 22.709 | 4 | 1.834 / 37.16 | element 3, asphere |
| 6 | -24.224 | 1 | air |  |
| 7 | infinity | 2 | air | stop |
| 8 | -9.481 | 1.5 | 1.49241 / 57.66 | element 4 |
| 9 | -10.258 | 23.855951 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 2.5892E-05 | 2.6583E-06 | -1.2446E-07 | 2.5845E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35 | mm | 0.14 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 23.9 | mm | 0.0956 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
