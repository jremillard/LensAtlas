# Projection television lens, 100 mm F/0.88, embodiment 1

- lens: US4875763A/embodiment-1
- source: US4875763A
- example: Embodiment 1, Table 1, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 0.88
- half_field_deg: 26.0
- magnification: -0.057
- wavelength_um: 0.5876
- reading: AI

## Description

A very fast lens for a television that throws the picture of a small tube on a large screen, by
Minolta. It has four lenses. The strongest one is glass, so that heat hardly changes the focus. The
second is a thin plastic lens with almost no power that corrects the picture. The patent gives the
dimensions for a focal length of 100.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1870.974 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.15 | 22.88 | 1.491/57.8 | asphere |
| 2 | infinity | 21.68 | air |  |
| 3 | 51.95 | 20.48 | 1.491/57.8 |  |
| 4 | 42.55 | 15.66 | air |  |
| 5 | 98.69 | 22.88 | 1.620/60.3 |  |
| 6 | -122.12 | 22.44 | air |  |
| 7 | -54.48 | 4.46 | 1.491/57.8 | asphere |
| 8 | infinity | 8.94 | air |  |
| 9 | infinity | 11.56 | 1.536/51.0 | face plate of the tube |
| 10 | infinity | 0 | air | phosphor, inner side of the tube face |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.371E-07 | 5.252E-11 | -7.0551E-14 | 1.5416E-17 | 3.3517E-22 | -4.1349E-25 | -1.8668E-29 |
| 7 | 0 | -1.7169E-06 | 2.4018E-09 | -2.4915E-12 | 1.585E-15 | -2.9213E-19 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | table header |
| image | distance from the last surface to the paraxial image | magnification -0.057 | 0 | mm | 1 | printed | table: the last surface is the phosphor |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The rays do not meet as well as in the other embodiments (within 1.1 for 85 % of the aperture).
  Focal length and the focal length of the second lens (16.9 times as long, Table 7) are right, so
  one of the aspheric terms may be misprinted.
- Object distance: calculated from the printed magnification. The light is traced from the screen to
  the tube, as the table is printed.
- The paraxial image lies 0.028 behind the phosphor, the best focus for the full aperture a little
  closer (focal length 100).
- The table was read by an AI from the text of the patent and traced before it was taken.
