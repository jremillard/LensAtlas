# Camera lens, 5 elements, 100 mm, f/3.3

- lens: US6600610B2/embodiment-3
- source: US6600610B2
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.3
- half_field_deg: 25.95
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Standard photographic lens". It has 5
elements and 4 aspheric surfaces. The focal length is 100 mm at f/3.3, with a half field of 25.95
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.95 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 172.1359 | 2.5584 | 1.51823 / 59 | element 1 |
| 2 | 32.0124 | 3.3381 | air |  |
| 3 | 28.9296 | 10.0158 | 1.49023 / 57.6 | element 2, asphere |
| 4 | 343.9777 | 24.3806 | air | asphere |
| 5 | infinity | 12.7916 | air | stop |
| 6 | -24.2396 | 2.8005 | 1.58364 / 30.3 | element 3, asphere |
| 7 | -1468.4269 | 0.0414 | air | asphere |
| 8 | 294.7299 | 10.2332 | 1.77252 / 49.6 | element 4 |
| 9 | -31.3387 | 0.4502 | air |  |
| 10 | 35.3904 | 6.9074 | 1.713 / 53.9 | element 5 |
| 11 | 32.0783 | 89.352525 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.234032 | 1.187E-07 | -9.4358E-12 | 1.2098E-14 | 3.0603E-19 |
| 4 | -0.038143 | -6.0514E-07 | -1.5922E-10 | -2.6199E-15 | 8.9792E-20 |
| 6 | 0.41751 | -2.2214E-07 | -4.2324E-10 | 5.3819E-15 | 1.2619E-19 |
| 7 | 0.079966 | 2.4837E-06 | -4.2395E-10 | -2.8358E-15 | 9.6267E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface with power |  | 89.352 | mm | 0.357 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
