# Camera lens, 6 elements, 3.405 mm, f/1.8

- lens: US12386151B2/embodiment-2
- source: US12386151B2
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 3.405
- f_number: 1.8
- half_field_deg: 71.8
- wavelength_um: 0.55
- reading: program

## Description

A camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 6
elements and 2 aspheric surfaces. The focal length is 3.405 mm at f/1.8, with a half field of 71.8
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.55 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.744 behind surface 6, calculated.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 71.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.791 | 0.5 | 1.6968 / 55.53 | element 1 |
| 2 | 3.957 | 5.013 | air |  |
| 3 | -6.453 | 4 | 1.8348 / 42.73 | element 2 |
| 4 | -9.778 | 0.501 | air |  |
| 5 | 9.3 | 2.668 | 1.6477 / 33.84 | element 3 |
| 6 | -18.785 | 2.22 | air |  |
| 7 | 7.434 | 1.511 | 1.6204 / 60.37 | element 4 |
| 8 | -6.519 | 0 | air |  |
| 9 | -6.519 | 0.5 | 1.9525 / 20.36 | element 5 |
| 10 | 22.115 | 1.875 | air |  |
| 11 | 16.615 | 1.131 | 1.8017 / 40.63 | element 6, asphere |
| 12 | -16.615 | 1 | air | asphere |
| 13 | infinity | 0.4 | 1.5233 / 54.52 |  |
| 14 | infinity | 0.6 | air |  |
| 15 | infinity | 0.4 | 1.5168 / 64.17 |  |
| 16 | infinity | 3.692 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 11 | 0.21975 | -4.8682E-04 | 1.1823E-04 | -3.4128E-05 | 1.3024E-05 | -2.7013E-06 | 3.4363E-07 | -2.5272E-08 |
| 12 | -31.49 | -4.3575E-04 | -1.7547E-05 | 5.0023E-05 | -1.4111E-05 | 2.9721E-06 | -4.2549E-07 | 3.9803E-08 |

| surface | A18 | A20 |
|---|---|---|
| 11 | 9.8701E-10 | -1.5479E-11 |
| 12 | -2.1207E-09 | 4.8905E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.405 | mm | 0.0136 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints d0 = -14.426 mm from the aperture S1 to the front of the first lens. The stop is
  this far behind the vertex of surface 1; the place behind the nearer surface is calculated from
  it.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
