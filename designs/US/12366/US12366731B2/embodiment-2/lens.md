# Camera lens, 7 elements, 4.069 mm, f/1.599

- lens: US12366731B2/embodiment-2
- source: US12366731B2
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 4.069
- f_number: 1.599
- half_field_deg: 70.9
- wavelength_um: 0.55
- reading: program

## Description

A camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 7
elements and one aspheric surface. The focal length is 4.069 mm at f/1.599, with a half field of
70.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.55 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.05 behind surface 6, calculated.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 70.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.318 | 0.8 | 1.6511 / 55.89 | element 1 |
| 2 | 4.396 | 5.334 | air | asphere |
| 3 | -7.296 | 4.457 | 1.7504 / 44.94 | element 2, asphere |
| 4 | -11.995 | 0.05 | air | asphere |
| 5 | 7.404 | 2.752 | 1.744 / 44.9 | element 3 |
| 6 | -84.809 | 1.105 | air |  |
| 7 | 9.784 | 0.859 | 1.4378 / 94.52 | element 4 |
| 8 | -30.568 | 0.05 | air |  |
| 9 | 8.913 | 1.772 | 1.6204 / 60.37 | element 5 |
| 10 | -4.703 | 0 | air |  |
| 11 | -4.703 | 0.5 | 1.7552 / 27.53 | element 6 |
| 12 | 7.532 | 1.044 | air |  |
| 13 | 11.264 | 5.467 | 1.5267 / 76.6 | element 7, asphere |
| 14 | -83.294 | 0.5 | air | asphere |
| 15 | infinity | 0.4 | 1.5233 / 54.52 |  |
| 16 | infinity | 0.4 | air |  |
| 17 | infinity | 0.3 | 1.5168 / 64.17 |  |
| 18 | infinity | 0.166 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.91305 | -1.8232E-04 | -2.8001E-05 | 6.1391E-06 | 4.9933E-07 | -3.1914E-07 | 4.8583E-08 | -3.6304E-09 |
| 4 | 6.6681 | 6.2602E-04 | 4.4327E-05 | -6.2094E-06 | 7.8802E-07 | 1.9008E-08 | -1.3652E-08 | 1.4315E-09 |
| 13 | -24.107 | -1.3326E-04 | -7.049E-04 | 2.6658E-04 | -7.6403E-05 | 1.341E-05 | -1.4522E-06 | 9.24E-08 |
| 14 | 0 | 1.6206E-03 | -1.0695E-03 | 2.37E-04 | -3.5316E-05 | 3.3865E-06 | -2.085E-07 | 7.9751E-09 |

| surface | A18 | A20 |
|---|---|---|
| 3 | 1.3739E-10 | -2.1064E-12 |
| 4 | -6.5412E-11 | 1.1702E-12 |
| 13 | -3.1391E-09 | 4.3907E-11 |
| 14 | -1.722E-10 | 1.6016E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.069 | mm | 0.0163 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints d0 = -14.443 mm from the aperture S1 to the front of the first lens. The stop is
  this far behind the vertex of surface 1; the place behind the nearer surface is calculated from
  it.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
