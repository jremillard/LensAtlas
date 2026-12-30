# Camera lens, 7 elements, 6.234 mm, f/1.646

- lens: US12687701B2/embodiment-2
- source: US12687701B2
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 6.234
- f_number: 1.646
- half_field_deg: 54.105
- wavelength_um: 0.555
- reading: program

## Description

A camera lens by AAC OPTICS (CHANGZHOU) CO., LTD. from the patent "Camera optical lens". It has 7
elements and 6 aspheric surfaces. The focal length is 6.234 mm at f/1.646, with a half field of
54.105 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.555 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: -0.722 behind surface 4, calculated.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 54.105 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -32.892 | 0.416 | 1.7738 / 47.17 | element 1, asphere |
| 2 | 10.971 | 1.972 | air | asphere |
| 3 | -6.886 | 4.566 | 1.497 / 81.59 | element 2 |
| 4 | -7.447 | 0.05 | air |  |
| 5 | 9.717 | 4.5 | 1.6131 / 60.61 | element 3 |
| 6 | -15.693 | 1.463 | air |  |
| 7 | 7.524 | 2.72 | 1.497 / 81.59 | element 4 |
| 8 | -7 | 0 | air |  |
| 9 | -7 | 0.939 | 1.7283 / 28.31 | element 5 |
| 10 | 19 | 0.381 | air |  |
| 11 | 5187.223 | 2.951 | 1.5831 / 59.46 | element 6, asphere |
| 12 | -6.196 | 0.8 | air | asphere |
| 13 | 4.801 | 0.494 | 1.8514 / 40.07 | element 7, asphere |
| 14 | 2.964 | 1.99 | air | asphere |
| 15 | infinity | 0.9 | 1.5168 / 64.21 |  |
| 16 | infinity | 0.288 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 57.849 | 7.1023E-03 | -9.7598E-04 | 9.1746E-05 | -5.6632E-06 | 2.1377E-07 | -4.3503E-09 | 3.8291E-11 |
| 2 | -4.9607 | 8.4447E-03 | -6.4118E-04 | -3.759E-05 | 2.2297E-05 | -3.1361E-06 | 2.0664E-07 | -5.4356E-09 |
| 11 | 0 | 1.9131E-03 | -4.9596E-05 | 3.359E-06 | -1.3566E-07 | -4.6087E-09 | 5.559E-10 | -1.3471E-11 |
| 12 | -17.843 | 2.4693E-03 | 9.4129E-05 | -3.1533E-06 | 5.8728E-08 | 2.9276E-09 | -4.7868E-11 | -6.7426E-12 |
| 13 | -3.7805 | -6.7012E-03 | 6.9499E-04 | -4.3513E-05 | 1.7468E-06 | -4.1743E-08 | 5.6335E-10 | -4.0771E-12 |
| 14 | -4.2436 | -5.5354E-03 | 5.2869E-04 | -3.3164E-05 | 1.3355E-06 | -3.2906E-08 | 4.8261E-10 | -4.1899E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.234 | mm | 0.0249 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The row of surface 11 in the aspheric table is printed one column too far to the left: 1.9131E-03
  stands under K and nothing under A_16. Here K is 0 and A_4 is 1.9131E-03, and so on. The spot
  shrinks from 182 µm to 3 µm on the axis and from 0.7 mm to 5 µm in the field.
- The patent prints d0 = -6.232 mm from the aperture S1 to the front of the first lens. The stop is
  this far behind the vertex of surface 1; the place behind the nearer surface is calculated from
  it.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
