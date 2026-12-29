# Projection television lens, 100 mm F/1.1, embodiment 7

- lens: US4830478A/embodiment-7
- source: US4830478A
- example: Embodiment 7, Table 7, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 1.1
- half_field_deg: 26.0
- magnification: -0.0514
- wavelength_um: 0.5876
- reading: AI

## Description

A very fast lens for a television that throws the picture of a small tube on a large screen, by
Minolta. It has five lenses. The strongest one is glass, so that heat hardly changes the focus; the
first and the last are plastic with aspheric surfaces. The patent gives the dimensions for a focal
length of 100.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2090.114 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2525.57 | 19.31 | 1.491/57.8 | asphere |
| 2 | -186.4 | 12.77 | air |  |
| 3 | 129.79 | 14.9 | 1.491/57.8 | asphere |
| 4 | -330.39 | 13.26 | air |  |
| 5 | 254.13 | 5.1 | 1.805/25.4 |  |
| 6 | 73.94 | 9.83 | air |  |
| 7 | 79.13 | 23.16 | 1.620/60.3 |  |
| 8 | -111.83 | 46.41 | air |  |
| 9 | -39.15 | 3.5 | 1.491/57.8 | asphere |
| 10 | infinity | 6.7 | air |  |
| 11 | infinity | 10.38 | 1.536/50.7 | face plate of the tube |
| 12 | infinity | 0 | air | phosphor, inner side of the tube face |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -9.9058E-07 | 9.5723E-11 | -9.0488E-15 | 0 | 0 | 0 | 0 |
| 3 | 0 | 5.4595E-07 | -1.6031E-10 | -6.8415E-15 | 0 | 0 | 0 | 0 |
| 9 | 0 | -6.8342E-07 | 3.0986E-09 | -2.1881E-12 | 8.4873E-16 | 8.6246E-20 | 2.8056E-23 | 3.9689E-27 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | table header |
| image | distance from the last surface to the paraxial image | magnification -0.0514 | 0 | mm | 1 | printed | table: the last surface is the phosphor |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: calculated from the printed magnification. The light is traced from the screen to
  the tube, as the table is printed.
- The paraxial image lies 0.093 behind the phosphor, the best focus for the full aperture a little
  closer (focal length 100).
- The table was read by an AI from the text of the patent and traced before it was taken.
