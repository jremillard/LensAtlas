# Camera lens, 5 elements, 35 mm, f/2.9

- lens: US5546236A/embodiment-1
- source: US5546236A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 5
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
has 5 elements and 2 aspheric surfaces. The focal length is 35 mm at f/2.9, with a half field of
31.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.1 | 3.7 | 1.79952 / 42.24 | element 1 |
| 2 | 47.575 | 1.8 | air |  |
| 3 | -81.214 | 1 | 1.76182 / 26.52 | element 2 |
| 4 | 12.022 | 1 | air | asphere |
| 5 | 55.892 | 3 | 1.83481 / 42.72 | element 3 |
| 6 | -11.342 | 1 | 1.53172 / 48.9 | element 4 |
| 7 | -106.986 | 1 | air |  |
| 8 | infinity | 2 | air | stop |
| 9 | -10.499 | 1.5 | 1.51633 / 64.15 | element 5 |
| 10 | -9.036 | 26.134656 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0.0396 | 6.6373E-05 | 1.3983E-06 | -9.7157E-09 | 4.2114E-10 |
| 10 | 0.3037 | 4.4302E-05 | -1.7498E-06 | 1.0177E-07 | -1.7446E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35 | mm | 0.14 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 26.1 | mm | 0.104 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
