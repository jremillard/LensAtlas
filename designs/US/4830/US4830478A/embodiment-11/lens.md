# Projection television lens, 100 mm F/1.05, embodiment 11

- lens: US4830478A/embodiment-11
- source: US4830478A
- example: Embodiment 11, Table 11, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 1.05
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

- Object at a distance of 2098.112 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.4 | 14.87 | 1.491/57.8 | asphere |
| 2 | 153.55 | 13.24 | air | asphere |
| 3 | 111.11 | 11.72 | 1.491/57.8 |  |
| 4 | -624.62 | 10.6 | air |  |
| 5 | 904.81 | 3.44 | 1.592/30.9 |  |
| 6 | 64.25 | 11.83 | air |  |
| 7 | 82.73 | 21.84 | 1.620/60.3 |  |
| 8 | -98.88 | 48.68 | air |  |
| 9 | -40.67 | 3.45 | 1.491/57.8 | asphere |
| 10 | infinity | 3.97 | air |  |
| 11 | infinity | 10.34 | 1.536/50.7 | face plate of the tube |
| 12 | infinity | 0 | air | phosphor, inner side of the tube face |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.8304E-08 | 1.8313E-10 | -9.9077E-14 | 0 | 0 | 0 | 0 |
| 2 | 0 | 7.1434E-07 | 2.3211E-10 | -7.9948E-14 | 0 | 0 | 0 | 0 |
| 9 | 0 | 3.5926E-07 | 3.0957E-09 | -2.567E-12 | 7.8909E-16 | 8.6315E-20 | 2.9372E-23 | 4.2101E-27 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | table header |
| image | distance from the last surface to the paraxial image | magnification -0.0514 | 0 | mm | 1 | printed | table: the last surface is the phosphor |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprints: the patent prints -153.55 for the radius of surface 2. It is +153.55, otherwise the
  focal length would be 53. The second aspheric surface is marked as surface 3. It is surface 2, as
  in embodiments 9 and 10: with it all rays meet within 0.3, on surface 3 they miss by 23.
- Object distance: calculated from the printed magnification. The light is traced from the screen to
  the tube, as the table is printed.
- The paraxial image lies 0.13 behind the phosphor, the best focus for the full aperture a little
  closer (focal length 100).
- The table was read by an AI from the text of the patent and traced before it was taken.
