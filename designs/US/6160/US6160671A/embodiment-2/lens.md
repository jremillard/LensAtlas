# Wide-angle lens, 9 elements, 1 mm, f/2.5

- lens: US6160671A/embodiment-2
- source: US6160671A
- example: TABLES 3 and 4 in text.md
- type: wide-angle lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.5
- half_field_deg: 41.5
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Fuji Photo Optical Co., Ltd. from the patent "Retro-focus lens". It has 9
elements and 4 aspheric surfaces. The focal length is 1 mm at f/2.5, with a half field of 41.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.816 | 0.306 | 1.50918 / 52 | element 1, asphere |
| 2 | -5.418 | 0.108 | air | asphere |
| 3 | 2.39 | 0.184 | 1.62041 / 60.3 | element 2 |
| 4 | 1.115 | 0.52 | air |  |
| 5 | 7.061 | 0.153 | 1.62041 / 60.3 | element 3 |
| 6 | 1.231 | 1.256 | air |  |
| 7 | 11.193 | 0.134 | 1.48749 / 70.4 | element 4 |
| 8 | 1.628 | 0.525 | 1.67003 / 47.2 | element 5 |
| 9 | -2.414 | 0.337 | air |  |
| 10 | infinity | 0.891 | air |  |
| 11 | -2.567 | 0.23 | 1.50918 / 52 | element 6, asphere |
| 12 | -2.445 | 0.145 | air | asphere |
| 13 | -2.414 | 0.142 | 1.84666 / 23.8 | element 7 |
| 14 | 2.296 | 0.566 | 1.5168 / 64.2 | element 8 |
| 15 | -1.761 | 0.008 | air |  |
| 16 | 7.551 | 0.511 | 1.7725 / 49.6 | element 9 |
| 17 | -2.063 | 0.849 | air |  |
| 18 | infinity | 2.105 | 1.5168 / 64.2 |  |
| 19 | infinity | -0.001405491 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.06463 | 6.1011E-02 | -4.8269E-03 | 8.0674E-04 | 1.6999E-05 |
| 2 | 0 | 6.5214E-02 | -1.9858E-03 | -2.6216E-04 | -6.3695E-07 |
| 11 | 1.4452 | -2.6432E-02 | -6.2042E-04 | 1.9473E-05 | 1.5208E-07 |
| 12 | -0.88742 | 9.0897E-02 | 6.1896E-04 | -3.4268E-05 | -1.3635E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | TABLES 3 and 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts the diaphragm between the second and the third lens group. Surface 10, a plane
  without glass, stands there.
- The lens is for a projector with a liquid crystal panel or for a camera: the long side (the
  screen) is in front. All lengths are scaled to a focal length of 1 mm.
- The patent uses a formula in which a sphere has K = 1. The conic constant K of this table is that
  number minus 1.
- No K is printed for surface 2: taken as spheres plus the aspheric terms. A parabola would change
  the picture very little.
- The table was read by an AI from the text of the patent and traced before it was taken.
