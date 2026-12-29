# Projection television lens, 100 mm F/1.1, embodiment 6

- lens: US4830478A/embodiment-6
- source: US4830478A
- example: Embodiment 6, Table 6, in text.md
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

- Object at a distance of 1510.647 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 104.81 | 10.76 | 1.491/57.8 | asphere |
| 2 | 495.19 | 8.37 | air |  |
| 3 | 65.23 | 13.84 | 1.517/64.1 |  |
| 4 | 131.62 | 12.04 | air |  |
| 5 | 121.18 | 3.57 | 1.805/25.4 |  |
| 6 | 54.7 | 14.45 | air |  |
| 7 | 77.5 | 23.69 | 1.620/60.3 |  |
| 8 | -102 | 42.3 | air |  |
| 9 | -39.81 | 3.48 | 1.491/57.8 | asphere |
| 10 | infinity | 7.82 | air |  |
| 11 | infinity | 10.3 | 1.536/50.7 | face plate of the tube |
| 12 | infinity | 0 | air | phosphor, inner side of the tube face |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -3.9306E-07 | -3.0059E-11 | -2.7883E-14 | 0 | 0 | 0 | 0 |
| 9 | 0 | 6.0497E-07 | 2.865E-09 | -2.5539E-12 | 8.991E-16 | 9.4519E-20 | 3.111E-23 | 4.46E-27 |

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
- The paraxial image lies 0.045 behind the phosphor, the best focus for the full aperture a little
  closer (focal length 100).
- The table was read by an AI from the text of the patent and traced before it was taken.
