# Wide-angle lens, 9 elements, 1 mm, f/2.5

- lens: US6160671A/embodiment-1
- source: US6160671A
- example: TABLES 1 and 2 in text.md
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
| 1 | -8.19 | 0.307 | 1.50918 / 52 | element 1, asphere |
| 2 | -6.091 | 0.108 | air | asphere |
| 3 | 2.263 | 0.184 | 1.58913 / 61.3 | element 2 |
| 4 | 1.073 | 0.528 | air |  |
| 5 | 21.612 | 0.153 | 1.58144 / 40.9 | element 3 |
| 6 | 1.239 | 1.223 | air |  |
| 7 | 20.827 | 0.134 | 1.5168 / 64.2 | element 4 |
| 8 | 1.479 | 0.48 | 1.72342 / 38 | element 5 |
| 9 | -2.881 | 0.274 | air |  |
| 10 | infinity | 0.825 | air |  |
| 11 | -2.363 | 0.23 | 1.50918 / 52 | element 6, asphere |
| 12 | -2.109 | 0.088 | air | asphere |
| 13 | -3.68 | 0.142 | 1.84666 / 23.8 | element 7 |
| 14 | 2.051 | 0.614 | 1.48749 / 70.4 | element 8 |
| 15 | -1.601 | 0.178 | air |  |
| 16 | 7.757 | 0.596 | 1.62041 / 60.3 | element 9 |
| 17 | -1.927 | 0.855 | air |  |
| 18 | infinity | 2.109 | 1.5168 / 64.2 |  |
| 19 | infinity | 0.0004468982 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.06852 | 5.5871E-02 | -4.6584E-03 | 7.9567E-04 | 1.7362E-05 |
| 2 | 0 | 5.7345E-02 | -2.1976E-03 | -2.3895E-04 | -3.3313E-08 |
| 11 | 0 | -2.2042E-02 | 4.8493E-04 | 1.8905E-05 | 1.4778E-07 |
| 12 | 0 | 9.3418E-02 | 4.5254E-04 | -3.3143E-05 | -1.3049E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | TABLES 1 and 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts the diaphragm between the second and the third lens group. Surface 10, a plane
  without glass, stands there.
- The lens is for a projector with a liquid crystal panel or for a camera: the long side (the
  screen) is in front. All lengths are scaled to a focal length of 1 mm.
- The patent uses a formula in which a sphere has K = 1. The conic constant K of this table is that
  number minus 1.
- No K is printed for surfaces 2, 11, 12: taken as spheres plus the aspheric terms. A parabola would
  change the picture very little.
- The table was read by an AI from the text of the patent and traced before it was taken.
