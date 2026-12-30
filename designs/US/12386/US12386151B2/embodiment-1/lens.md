# Camera lens, 6 elements, 3.366 mm, f/1.8

- lens: US12386151B2/embodiment-1
- source: US12386151B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 3.366
- f_number: 1.8
- half_field_deg: 66.715
- wavelength_um: 0.55
- reading: program

## Description

A camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 6
elements and 2 aspheric surfaces. The focal length is 3.366 mm at f/1.8, with a half field of 66.715
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.55 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.099 behind surface 6, calculated.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 66.715 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.278 | 1.2 | 1.6968 / 55.53 | element 1 |
| 2 | 3.212 | 4.052 | air |  |
| 3 | -5.165 | 2.462 | 1.8348 / 42.73 | element 2 |
| 4 | -7.509 | 0.09 | air |  |
| 5 | 6.644 | 2.188 | 1.6477 / 33.84 | element 3 |
| 6 | -23.524 | 1.031 | air |  |
| 7 | 6.525 | 1.912 | 1.6204 / 60.37 | element 4 |
| 8 | -6.525 | 0 | air |  |
| 9 | -6.525 | 0.6 | 1.9525 / 20.36 | element 5 |
| 10 | 12.58 | 0.42 | air |  |
| 11 | 13.092 | 1.295 | 1.8017 / 40.63 | element 6, asphere |
| 12 | -11.236 | 1 | air | asphere |
| 13 | infinity | 0.4 | 1.5233 / 54.52 |  |
| 14 | infinity | 0.6 | air |  |
| 15 | infinity | 0.4 | 1.5168 / 64.17 |  |
| 16 | infinity | 3.352 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 11 | -21.765 | 4.1269E-04 | -6.4982E-04 | 3.8697E-04 | -1.6369E-04 | 4.4967E-05 | -8.0175E-06 | 9.0025E-07 |
| 12 | -13.188 | 9.5827E-04 | -1.3082E-03 | 8.6609E-04 | -3.4481E-04 | 8.7325E-05 | -1.4157E-05 | 1.4261E-06 |

| surface | A18 | A20 |
|---|---|---|
| 11 | -5.7812E-08 | 1.6125E-09 |
| 12 | -8.1277E-08 | 1.9995E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.366 | mm | 0.0135 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints d0 = -10.091 mm from the aperture S1 to the front of the first lens. The stop is
  this far behind the vertex of surface 1; the place behind the nearer surface is calculated from
  it.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
