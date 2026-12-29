# Projection television lens, 100 mm F/1.1, embodiment 3

- lens: US4830478A/embodiment-3
- source: US4830478A
- example: Embodiment 3, Table 3, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 1.1
- half_field_deg: 26.0
- magnification: -0.0735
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

- Object at a distance of 1497.729 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 128.81 | 18.64 | 1.491/57.8 | asphere |
| 2 | 761.21 | 18.51 | air |  |
| 3 | 122.89 | 11.14 | 1.491/57.8 | asphere |
| 4 | 4987.4 | 10.48 | air |  |
| 5 | 188.82 | 5.21 | 1.805/25.4 |  |
| 6 | 75.89 | 9.07 | air |  |
| 7 | 86.19 | 23.17 | 1.620/60.3 |  |
| 8 | -93.34 | 44.16 | air |  |
| 9 | -39.63 | 3.49 | 1.491/57.8 | asphere |
| 10 | infinity | 9.82 | air |  |
| 11 | infinity | 10.33 | 1.536/50.7 | face plate of the tube |
| 12 | infinity | 0 | air | phosphor, inner side of the tube face |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -5.0693E-07 | -3.7053E-11 | -8.4144E-15 | 0 | 0 | 0 | 0 |
| 3 | 0 | -1.8692E-09 | -9.2103E-12 | -5.1426E-14 | 0 | 0 | 0 | 0 |
| 9 | 0 | -6.4958E-07 | 3.5222E-09 | -2.3509E-12 | 8.5944E-16 | 8.7872E-20 | 2.9566E-23 | 4.2391E-27 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | table header |
| image | distance from the last surface to the paraxial image | magnification -0.0735 | 0 | mm | 1 | printed | table: the last surface is the phosphor |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: calculated from the printed magnification. The light is traced from the screen to
  the tube, as the table is printed.
- The paraxial image lies 0.092 behind the phosphor, the best focus for the full aperture a little
  closer (focal length 100).
- The table was read by an AI from the text of the patent and traced before it was taken.
