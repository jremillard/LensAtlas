# Miniature camera lens, 6 elements, 1.298 mm, f/2

- lens: US12585084B2/embodiment-2
- source: US12585084B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 1.298
- f_number: 2
- half_field_deg: 98
- wavelength_um: 0.55
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Optical camera lens". It
has 6 elements and 8 aspheric surfaces. The focal length is 1.298 mm at f/2, with a half field of 98
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.55 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.35 behind surface 6, calculated.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 98 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.617 | 2.082 | 1.71 / 46.31 | element 1 |
| 2 | 3.395 | 3.988 | air |  |
| 3 | -5.786 | 0.934 | 1.537 / 55.98 | element 2, asphere |
| 4 | 2.353 | 1.594 | air | asphere |
| 5 | 5.081 | 3.717 | 1.8931 / 23.91 | element 3 |
| 6 | -8.788 | 0.464 | air |  |
| 7 | 5.024 | 1.081 | 1.537 / 55.98 | element 4, asphere |
| 8 | -2.352 | 0 | air | asphere |
| 9 | -2.352 | 0.258 | 1.661 / 20.53 | element 5, asphere |
| 10 | 5.119 | 0.357 | air | asphere |
| 11 | 2.487 | 1.834 | 1.537 / 55.98 | element 6, asphere |
| 12 | -4.923 | 0.512 | air | asphere |
| 13 | infinity | 0.3 | 1.52 / 54.5 |  |
| 14 | infinity | 0.146 | air |  |
| 15 | infinity | 0.4 | 1.5168 / 64.17 |  |
| 16 | infinity | 1.518 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -29.9356 | 1.1027E-02 | -3.875E-03 | 7.8382E-04 | -1.0528E-04 | 9.478E-06 | -5.607E-07 | 2.0717E-08 |
| 4 | -0.201384 | 3.3649E-02 | -3.5497E-03 | -6.9439E-03 | 6.7533E-03 | -3.4451E-03 | 1.1001E-03 | -2.1763E-04 |
| 7 | 8.21968 | -6.475E-03 | 4.6953E-03 | -1.4172E-02 | 2.7424E-02 | -2.9595E-02 | 1.8997E-02 | -6.8492E-03 |
| 8 | -2.33449 | -2.9313E-01 | 8.3252E-01 | -2.1691E+00 | 4.3676E+00 | -6.108E+00 | 5.5637E+00 | -3.1347E+00 |
| 9 | -2.33449 | -2.9313E-01 | 8.3252E-01 | -2.1691E+00 | 4.3676E+00 | -6.108E+00 | 5.5637E+00 | -3.1347E+00 |
| 10 | -76.3229 | -3.8589E-02 | 6.7495E-02 | -7.0199E-02 | 4.883E-02 | -2.2477E-02 | 6.6059E-03 | -1.1658E-03 |
| 11 | -5.9536 | -2.9831E-02 | 2.4726E-02 | -1.5701E-02 | 7.0029E-03 | -2.0783E-03 | 3.9929E-04 | -4.6811E-05 |
| 12 | -5.67525 | -2.1879E-03 | -4.8819E-03 | 3.8996E-03 | -1.7972E-03 | 4.9804E-04 | -7.8063E-05 | 6.8095E-06 |

| surface | A18 | A20 |
|---|---|---|
| 3 | -4.1623E-10 | 2.8553E-12 |
| 4 | 2.4367E-05 | -1.1776E-06 |
| 7 | 1.2762E-03 | -1.2007E-04 |
| 8 | 9.8789E-01 | -1.3279E-01 |
| 9 | 9.8789E-01 | -1.3279E-01 |
| 10 | 1.0935E-04 | -3.5106E-06 |
| 11 | 3.1553E-06 | -1.3E-07 |
| 12 | -2.844E-07 | -2.6641E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.298 | mm | 0.006 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints d0 = -12.665 mm from the aperture S1 to the front of the first lens. The stop is
  this far behind the vertex of surface 1; the place behind the nearer surface is calculated from
  it.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
