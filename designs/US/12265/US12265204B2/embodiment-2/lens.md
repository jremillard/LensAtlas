# Miniature camera lens, 6 elements, 3.895 mm, f/2.8

- lens: US12265204B2/embodiment-2
- source: US12265204B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 3.895
- f_number: 2.8
- half_field_deg: 34.12
- wavelength_um: 0.55
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.895 mm at f/2.8, with a half field of
34.12 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.55 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.148 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.12 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.601 | 1.116 | 1.5352 / 56.09 | element 1, asphere |
| 2 | 83.13 | 0.309 | air | asphere |
| 3 | -2.401 | 0.3 | 1.6713 / 19.24 | element 2, asphere |
| 4 | -3.964 | 0.05 | air | asphere |
| 5 | 2202.048 | 0.356 | 1.5639 / 38.77 | element 3, asphere |
| 6 | 8007.451 | 0.099 | air | asphere |
| 7 | -2.453 | 0.314 | 1.6713 / 19.24 | element 4, asphere |
| 8 | -4.595 | 0.081 | air | asphere |
| 9 | 2.628 | 0.45 | 1.5602 / 39.54 | element 5, asphere |
| 10 | -6.633 | 0.226 | air | asphere |
| 11 | 1.985 | 0.331 | 1.5352 / 56.09 | element 6, asphere |
| 12 | 0.851 | 0.203 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.639 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.6567E-03 | -2.044E-01 | 2.5849E+00 | -1.9758E+01 | 9.1691E+01 | -2.6257E+02 | 4.5228E+02 |
| 2 | 0 | -7.77E-02 | -2.4098E-01 | 1.4155E+00 | -8.2446E+00 | 2.8974E+01 | -6.3292E+01 | 8.3876E+01 |
| 3 | 0 | -7.0589E-02 | 5.4321E-01 | -7.2853E+00 | 3.9327E+01 | -1.2602E+02 | 2.491E+02 | -2.972E+02 |
| 4 | 0 | 1.4475E-01 | 1.3599E-01 | -2.3579E+00 | 6.9494E+00 | -7.1482E+00 | -4.8737E+00 | 1.843E+01 |
| 5 | 0 | 1.7359E-02 | -3.1957E-01 | 1.5109E+00 | -6.5529E+00 | 1.7303E+01 | -2.5952E+01 | 2.0838E+01 |
| 6 | 0 | -3.0557E-01 | 3.9703E-01 | -1.6392E-02 | -1.2823E+00 | 3.0586E+00 | -3.8249E+00 | 2.8165E+00 |
| 7 | 1.2641 | -3.1659E-01 | 2.224E+00 | -7.4976E+00 | 1.6934E+01 | -2.543E+01 | 2.4694E+01 | -1.4789E+01 |
| 8 | 4.8932 | -3.9149E-01 | 1.6848E+00 | -4.5236E+00 | 7.9982E+00 | -9.2258E+00 | 6.8336E+00 | -3.118E+00 |
| 9 | -15.471 | 1.3545E-01 | -4.3097E-01 | 4.6692E-01 | -2.3572E-01 | -1.4294E-02 | 7.001E-02 | -3.1048E-02 |
| 10 | 9.8033 | 4.8606E-01 | -1.1512E+00 | 1.5121E+00 | -1.2404E+00 | 6.5019E-01 | -2.1862E-01 | 4.5684E-02 |
| 11 | -30 | -3.211E-01 | -3.1401E-02 | 2.4272E-01 | -1.6664E-01 | 5.4982E-02 | -9.7446E-03 | 8.5688E-04 |
| 12 | -5.8166 | -2.6207E-01 | 1.9749E-01 | -1.0041E-01 | 3.1458E-02 | -5.0601E-03 | 1.6953E-05 | 1.4022E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -4.2927E+02 | 1.7238E+02 |
| 2 | -6.1631E+01 | 1.9381E+01 |
| 3 | 1.9682E+02 | -5.5464E+01 |
| 4 | -1.6165E+01 | 4.9465E+00 |
| 5 | -7.8914E+00 | 8.9715E-01 |
| 6 | -1.1593E+00 | 2.0559E-01 |
| 7 | 4.9489E+00 | -7.0932E-01 |
| 8 | 7.9471E-01 | -8.6432E-02 |
| 9 | 5.8273E-03 | -4.1373E-04 |
| 10 | -5.4003E-03 | 2.7558E-04 |
| 11 | -2.3426E-05 | -1.041E-06 |
| 12 | -2.1816E-05 | 1.0908E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.895 | mm | 0.0156 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A_8 of surface 11 is printed 2.4272E+00. It is read as 2.4272E-01: with the printed value no light
  gets through beyond the middle of the field, with this one the spot is 1 µm on the axis and 16 µm
  at 70 percent of the field.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
