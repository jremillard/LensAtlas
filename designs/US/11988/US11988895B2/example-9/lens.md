# Viewfinder eyepiece, 4 elements, 19.4 mm

- lens: US11988895B2/example-9
- source: US11988895B2
- example: Numerical example 9, in text.md
- type: viewfinder eyepiece
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 19.4
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder eyepiece by CANON KABUSHIKI KAISHA from the patent "Observation optical system and
apparatus having the same". It has 4 elements and five aspheric surfaces. The focal length is 19.4
mm. It shows the small display of an electronic viewfinder to the eye, 23 mm behind the last glass.
The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0 from surface 1.
- Stop: surface 15.
- F-number: not given. No expected value depends on it. Use F/4 for drawings.
- Field: object heights up to 3.217.
- Image plane: none, the light leaves parallel.

| position | setting (dioptres) | focal length | d4 | d12 |
|---|---|---|---|---|
| 1 | 0 | 19.4 | 2.76 | 2.61 |
| 2 | -1 | 19.4 | 2.4 | 3.01 |
| 3 | -5 | 19.4 | 1.07 | 4.29 |
| 4 | 2 | 19.4 | 3.87 | 1.44 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.7 | 1.521 / 65.1 | cover glass of the display |
| 2 | infinity | 2.4 | air |  |
| 3 | infinity | 5.5 | 1.834 / 37.2 | prism, unfolded |
| 4 | infinity | d4 | air |  |
| 5 | 80.942 | 4.31 | 1.76802 / 49.2 | element 1 |
| 6 | -17.118 | 3.84 | air | asphere |
| 7 | -7.014 | 1.5 | 1.6355 / 23.9 | element 2, asphere |
| 8 | -29.619 | 0.3 | air | asphere |
| 9 | 33.202 | 6.8 | 1.535 / 55.7 | element 3 |
| 10 | -12.491 | 0.4 | air | asphere |
| 11 | -231.468 | 2.2 | 1.535 / 55.7 | element 4, asphere |
| 12 | -38.773 | d12 | air |  |
| 13 | infinity | 1 | 1.49171 / 57.4 | cover glass |
| 14 | infinity | 23 | air |  |
| 15 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -0.340902 | -8.45938E-06 | -7.30356E-07 | 1.19537E-08 | -4.78498E-11 |
| 7 | -0.834256 | -3.07734E-05 | -5.022E-07 | 1.44453E-08 | -2.23447E-11 |
| 8 | 1.61326 | 9.82052E-05 | -8.1478E-07 | -4.37799E-09 | 4.12233E-11 |
| 10 | -0.902152 | 4.56397E-05 | 1.40184E-07 | 4.5244E-09 | -2.34725E-11 |
| 11 | 0 | 3.05411E-10 | 8.29368E-11 | -1.89591E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 19.4 | mm | 0.06 | printed | numerical example 9 in text.md |
| f_2 | focal length | position 2 | 19.4 | mm | 0.06 | printed | numerical example 9 in text.md |
| f_3 | focal length | position 3 | 19.4 | mm | 0.06 | printed | numerical example 9 in text.md |
| f_4 | focal length | position 4 | 19.4 | mm | 0.06 | printed | numerical example 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light runs from the display, which touches surface 1, to the eye. At the setting 0 it leaves
  parallel. The four settings give -0.1, -1.0, -4.5, 2.9 dioptres when calculated from the table.
  The outer two are ends of the range and not exact.
- Rays traced backward from a pupil of 4 mm meet on the display within 5 micrometers up to its
  corner, and reach 3.221 mm there; half of the printed diagonal is 3.217 mm.
- Field: half of the printed diagonal of the display. The printed pupil diameter is 10 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
