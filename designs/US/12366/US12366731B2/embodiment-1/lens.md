# Camera lens, 7 elements, 4.005 mm, f/1.508

- lens: US12366731B2/embodiment-1
- source: US12366731B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 4.005
- f_number: 1.508
- half_field_deg: 70
- wavelength_um: 0.55
- reading: program

## Description

A camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 7
elements and 4 aspheric surfaces. The focal length is 4.005 mm at f/1.508, with a half field of 70
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.55 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 2.275 behind surface 6, calculated.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 70 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.041 | 1.559 | 1.883 / 40.81 | element 1 |
| 2 | 4.62 | 4.712 | air |  |
| 3 | -8.99 | 5 | 1.7504 / 45.51 | element 2, asphere |
| 4 | -36.283 | 0.1 | air | asphere |
| 5 | 17.952 | 2.828 | 1.883 / 40.81 | element 3 |
| 6 | -18.67 | 1.636 | air |  |
| 7 | 8.908 | 3.522 | 1.4378 / 94.52 | element 4 |
| 8 | -15.24 | 0.11 | air |  |
| 9 | 7.214 | 2.58 | 1.497 / 81.61 | element 5 |
| 10 | -9.646 | 0 | air |  |
| 11 | -9.646 | 0.7 | 1.8081 / 22.76 | element 6 |
| 12 | 9.587 | 1.256 | air |  |
| 13 | 10.996 | 3.213 | 1.5267 / 76.46 | element 7, asphere |
| 14 | -179.802 | 0.5 | air | asphere |
| 15 | infinity | 0.5 | 1.5233 / 54.52 |  |
| 16 | infinity | 0.9 | air |  |
| 17 | infinity | 0.5 | 1.5168 / 64.17 |  |
| 18 | infinity | 0.987 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0.027499 | -2.2409E-04 | -1.9396E-05 | 9.33E-06 | -1.7869E-06 | 2.0852E-07 | -1.4979E-08 | 6.4838E-10 |
| 4 | 52.196 | 2.0747E-04 | 2.3501E-05 | -3.9861E-06 | 6.6511E-07 | -6.7162E-08 | 4.2699E-09 | -1.6452E-10 |
| 13 | -77.727 | 4.1713E-03 | -1.5417E-03 | 2.9134E-04 | -4.1352E-05 | 3.9143E-06 | -2.4279E-07 | 9.5359E-09 |
| 14 | -496.55 | -9.7873E-04 | -2.6313E-04 | 7.1612E-05 | -1.3213E-05 | 1.5285E-06 | -1.1084E-07 | 4.9057E-09 |

| surface | A18 | A20 |
|---|---|---|
| 3 | -1.5335E-11 | 1.505E-13 |
| 4 | 3.5091E-12 | -3.1103E-14 |
| 13 | -2.1379E-10 | 2.0686E-12 |
| 14 | -1.2045E-10 | 1.2538E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.005 | mm | 0.016 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints d0 = -16.474 mm from the aperture S1 to the front of the first lens. The stop is
  this far behind the vertex of surface 1; the place behind the nearer surface is calculated from
  it.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
