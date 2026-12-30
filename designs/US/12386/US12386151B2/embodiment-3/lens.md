# Camera lens, 6 elements, 3.297 mm, f/1.8

- lens: US12386151B2/embodiment-3
- source: US12386151B2
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 3.297
- f_number: 1.8
- half_field_deg: 69.325
- wavelength_um: 0.55
- reading: program

## Description

A camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 6
elements and 4 aspheric surfaces. The focal length is 3.297 mm at f/1.8, with a half field of 69.325
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.55 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.435 behind surface 6, calculated.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 69.325 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.268 | 1.063 | 1.6968 / 55.53 | element 1 |
| 2 | 3.731 | 4.439 | air |  |
| 3 | -5.58 | 4 | 1.8348 / 42.73 | element 2 |
| 4 | -12.298 | 0.089 | air |  |
| 5 | 4.485 | 2.664 | 1.6477 / 33.84 | element 3, asphere |
| 6 | -89.258 | 0.534 | air | asphere |
| 7 | 7.666 | 1.075 | 1.6204 / 60.37 | element 4 |
| 8 | -6.39 | 0 | air |  |
| 9 | -6.39 | 0.5 | 1.9525 / 20.36 | element 5 |
| 10 | 9.886 | 0.331 | air |  |
| 11 | 1183.644 | 0.781 | 1.8017 / 40.63 | element 6, asphere |
| 12 | -5.948 | 1.6 | air | asphere |
| 13 | infinity | 0.4 | 1.5168 / 64.17 |  |
| 14 | infinity | 4.418 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 5 | 0.22721 | 3.0254E-04 | 5.838E-05 | 2.8124E-05 | -1.7774E-05 | 6.2943E-06 | -1.2315E-06 | 1.3947E-07 |
| 6 | -32334 | -5.0419E-05 | 4.6237E-03 | -3.3653E-03 | 1.7712E-03 | -6.1309E-04 | 1.3796E-04 | -1.925E-05 |
| 11 | -199 | 2.8531E-04 | 2.9846E-05 | -6.9317E-05 | 6.9444E-05 | -3.582E-05 | 1.0607E-05 | -1.7195E-06 |
| 12 | -4.4643 | -1.7891E-03 | -1.7342E-04 | 4.1375E-04 | -3.1371E-04 | 1.3694E-04 | -3.6249E-05 | 5.8008E-06 |

| surface | A18 | A20 |
|---|---|---|
| 5 | -8.5164E-09 | 2.2117E-10 |
| 6 | 1.5067E-06 | -4.9996E-08 |
| 11 | 1.4366E-07 | -4.6473E-09 |
| 12 | -5.1458E-07 | 1.9593E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.297 | mm | 0.0132 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints d0 = -12.69 mm from the aperture S1 to the front of the first lens. The stop is
  this far behind the vertex of surface 1; the place behind the nearer surface is calculated from
  it.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
