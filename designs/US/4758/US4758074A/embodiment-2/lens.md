# Projection television lens, 100 mm F/1.05, embodiment 2

- lens: US4758074A/embodiment-2
- source: US4758074A
- example: Embodiment 2, Table 2, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 1.05
- magnification: -0.126
- wavelength_um: 0.5876
- reading: AI

## Description

A very fast lens for a television that throws the picture of a small tube on a large screen, by
Minolta. It has four lenses. The strongest one is glass, so that heat hardly changes the focus; the
first and the last are plastic with an aspheric surface. The patent gives the dimensions for a focal
length of 100.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 950.9828 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.3 | 26.15 | 1.491/57.8 | asphere |
| 2 | -331.99 | 21.95 | air |  |
| 3 | 1030.59 | 6.54 | 1.592/30.9 |  |
| 4 | 75.64 | 8.5 | air |  |
| 5 | 87.51 | 22.23 | 1.620/60.3 |  |
| 6 | -100 | 49.12 | air |  |
| 7 | -42.09 | 4.67 | 1.491/57.8 | asphere |
| 8 | infinity | 0.01 | air |  |
| 9 | infinity | 22.76 | 1.536/50.7 | face plate of the tube |
| 10 | infinity | 0 | air | phosphor, inner side of the tube face |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -4.6893E-07 | -1.0637E-10 | 1.4122E-15 | 4.9309E-19 | -1.3292E-21 |
| 7 | 0 | 2.4629E-06 | -7.1711E-09 | 1.0783E-11 | -7.0781E-15 | 1.8469E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | table header |
| image | distance from the last surface to the paraxial image | magnification -0.126 | 0 | mm | 1 | printed | table: the last surface is the phosphor |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: calculated from the printed magnification. The light is traced from the screen to
  the tube, as the table is printed.
- The paraxial image lies 0.91 behind the phosphor, the best focus for the full aperture a little
  closer (focal length 100).
- The table was read by an AI from the text of the patent and traced before it was taken.
