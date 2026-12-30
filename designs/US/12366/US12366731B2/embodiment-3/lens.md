# Camera lens, 7 elements, 4.095 mm, f/1.604

- lens: US12366731B2/embodiment-3
- source: US12366731B2
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 4.095
- f_number: 1.604
- half_field_deg: 69.7
- wavelength_um: 0.55
- reading: program

## Description

A camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 7
elements and 4 aspheric surfaces. The focal length is 4.095 mm at f/1.604, with a half field of 69.7
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.55 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 3.544 behind surface 6, calculated.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 69.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.596 | 1.462 | 1.883 / 40.81 | element 1 |
| 2 | 5.395 | 6.012 | air |  |
| 3 | -8.616 | 9.007 | 1.7504 / 44.94 | element 2, asphere |
| 4 | -68.469 | 0.05 | air | asphere |
| 5 | 19.112 | 1.817 | 1.883 / 40.81 | element 3 |
| 6 | -20.731 | 3.312 | air |  |
| 7 | 8.229 | 3.951 | 1.4378 / 94.52 | element 4 |
| 8 | -12.828 | 0.05 | air |  |
| 9 | 19.333 | 1.823 | 1.497 / 81.61 | element 5 |
| 10 | -7.047 | 0 | air |  |
| 11 | -7.047 | 0.612 | 1.8081 / 22.76 | element 6 |
| 12 | 409.423 | 1.837 | air |  |
| 13 | -2739332.523 | 3.849 | 1.5267 / 76.6 | element 7, asphere |
| 14 | 5735918.248 | 0.5 | air | asphere |
| 15 | infinity | 0.4 | 1.5233 / 54.52 |  |
| 16 | infinity | 2.172 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.18769 | -6.3089E-05 | -1.8101E-05 | 3.967E-06 | -4.1549E-07 | 2.5257E-08 | -9.1236E-10 | 1.9234E-11 |
| 4 | 25.84 | 1.5472E-04 | 1.0812E-05 | -1.8402E-06 | 2.2945E-07 | -1.775E-08 | 8.9122E-10 | -2.8425E-11 |
| 13 | 0 | -0.0013427 | -2.4857E-05 | -6.9004E-08 | 7.6778E-07 | -1.3077E-07 | 1.1284E-08 | -5.507E-10 |
| 14 | 0 | -0.0010814 | -2.1229E-05 | 5.5042E-06 | -3.5547E-07 | 1.5014E-08 | -3.761E-10 | 5.4377E-12 |

| surface | A18 | A20 |
|---|---|---|
| 3 | -2.1685E-13 | 1.0002E-15 |
| 4 | 5.2312E-13 | -4.2051E-15 |
| 13 | 1.4501E-11 | -1.577E-13 |
| 14 | -4.3276E-14 | 1.5214E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.095 | mm | 0.0164 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints d0 = -21.892 mm from the aperture S1 to the front of the first lens. The stop is
  this far behind the vertex of surface 1; the place behind the nearer surface is calculated from
  it.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The aspheric table was missing or wrong here and was added from the text of the patent.
