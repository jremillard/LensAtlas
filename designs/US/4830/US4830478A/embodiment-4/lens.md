# Projection television lens, 100 mm F/1.05, embodiment 4

- lens: US4830478A/embodiment-4
- source: US4830478A
- example: Embodiment 4, Table 4, in text.md
- type: projection lens
- elements: 6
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

- Object at a distance of 2097.016 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 108.49 | 15.71 | 1.491/57.8 | asphere |
| 2 | 243.3 | 16.15 | air | asphere |
| 3 | 80.26 | 12.4 | 1.620/60.3 |  |
| 4 | 288.7 | 8.6 | air |  |
| 5 | 219.49 | 3.44 | 1.805/25.4 |  |
| 6 | 68.73 | 10 | air |  |
| 7 | 83.89 | 21.36 | 1.620/60.3 |  |
| 8 | -104.29 | 49.32 | air |  |
| 9 | -40.82 | 3.44 | 1.491/57.8 | asphere |
| 10 | infinity | 6.64 | 1.410/51.5 |  |
| 11 | infinity | 10.33 | 1.536/50.7 | face plate of the tube |
| 12 | infinity | 0 | air | phosphor, inner side of the tube face |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -7.1709E-08 | -7.9147E-12 | 1.0125E-13 | -2.1442E-17 | 0 | 0 | 0 |
| 2 | 0 | 4.0397E-07 | 1.4996E-10 | 8.1032E-14 | 0 | 0 | 0 | 0 |
| 9 | 0 | -1.4829E-06 | 3.1587E-09 | -1.993E-12 | 6.3341E-16 | 6.1376E-20 | 2.7615E-23 | 4.2441E-27 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | table header |
| image | distance from the last surface to the paraxial image | magnification -0.0514 | 0 | mm | 1 | printed | table: the last surface is the phosphor |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space between the lens and the tube is filled with a liquid of index 1.410 to avoid
  reflections.
- Object distance: calculated from the printed magnification. The light is traced from the screen to
  the tube, as the table is printed.
- The paraxial image lies 0.29 behind the phosphor, the best focus for the full aperture a little
  closer (focal length 100).
- The table was read by an AI from the text of the patent and traced before it was taken.
