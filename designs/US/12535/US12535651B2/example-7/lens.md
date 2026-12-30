# Viewfinder eyepiece, 5 elements, 20.35 mm

- lens: US12535651B2/example-7
- source: US12535651B2
- example: Numerical Example 7, in text.md
- type: viewfinder eyepiece
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 20.35
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder eyepiece by Canon Kabushiki Kaisha from the patent "Display optical system, display
apparatus, and image pickup apparatus". It has 5 elements and nine aspheric surfaces. The focal
length is 20.35 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0 from surface 1.
- Stop: surface 13.
- Aperture: not given. No expected value depends on it. Use a pupil of 6 mm at the eye for drawings.
- Field: object heights up to 8.2.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | focal length | d2 |
|---|---|---|
| 1 | 20.35 | 5.0122 |
| 2 |  | 3.5399 |
| 3 |  | 6.3625 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.7 | 1.521 / 65.12 | cover glass of the display |
| 2 | infinity | d2 | air |  |
| 3 | -29.2127 | 6.5 | 1.535 / 55.73 | element 1, asphere |
| 4 | -12.3465 | 0.3 | air | asphere |
| 5 | 10000 | 6.4 | 1.76802 / 49.24 | element 2 |
| 6 | -15.5897 | 2.8934 | air | asphere |
| 7 | -9.0377 | 2.049 | 1.6355 / 23.89 | element 3, asphere |
| 8 | -947.8017 | 0.9296 | air | asphere |
| 9 | -50.5301 | 6.5 | 1.535 / 55.73 | element 4, asphere |
| 10 | -14.6367 | 0.3 | air | asphere |
| 11 | -5000 | 2.6648 | 1.76802 / 49.24 | element 5, asphere |
| 12 | -43.52986 | 25 | air | asphere |
| 13 | infinity | -999.4733 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -6.4432E-05 | -2.763E-06 | 6.286E-08 | -2.7569E-10 |
| 4 | 0 | 1.7162E-04 | -7.7544E-07 | 8.7148E-09 | 1.1907E-11 |
| 6 | -0.87122 | -4.1368E-05 | 9.0862E-07 | -6.6561E-09 | 1.6357E-11 |
| 7 | -0.55283 | 2.623E-04 | -9.0958E-07 | -1.8542E-09 | 3.3484E-11 |
| 8 | 0 | 3.6528E-05 | -8.7802E-07 | 4.4695E-09 | -7.0348E-12 |
| 9 | 0 | 5.9399E-05 | -1.1252E-07 | -6.069E-12 | 0 |
| 10 | -1.8632 | -4.9828E-05 | 5.8183E-07 | -2.3273E-09 | 2.2602E-12 |
| 11 | 0 | -1.1034E-04 | 1.3906E-07 | 2.9331E-09 | -8.0647E-12 |
| 12 | -1.1262 | -7.0878E-05 | -1.6752E-07 | 3.8443E-09 | -8.5776E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.35 | mm | 0.02 | printed | Table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Seen from the pupil of the eye, the display (surface 1) appears at -1.00, -4.30 and 2.32 dioptres
  in the three positions. The patent prints -1, -4.3 and 2.3.
- The focal length is printed once. It belongs to position 1, the standard setting.
- The full angle of view is printed as 43.5 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
