# Projection television lens, 100 mm F/1.04, embodiment 3

- lens: US4875763A/embodiment-3
- source: US4875763A
- example: Embodiment 3, Table 3, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 1.04
- half_field_deg: 26.5
- magnification: -0.061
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

- Object at a distance of 1788.813 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95 | 17.76 | 1.491/57.8 | asphere |
| 2 | 3054.46 | 7.35 | air |  |
| 3 | 63.08 | 6.92 | 1.491/57.8 |  |
| 4 | 59.15 | 40.32 | air |  |
| 5 | 126.24 | 16.01 | 1.620/60.3 |  |
| 6 | -134.52 | 46.22 | air |  |
| 7 | -40.92 | 3.43 | 1.491/57.8 | asphere |
| 8 | infinity | 3.57 | air |  |
| 9 | infinity | 10.3 | 1.536/50.7 | face plate of the tube |
| 10 | infinity | 0 | air | phosphor, inner side of the tube face |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -3.4117E-07 | 1.6365E-11 | -6.1275E-14 | 2.0273E-17 | -3.072E-21 | 0 | 0 |
| 7 | 0 | -3.535E-06 | 2.0649E-08 | -3.8217E-11 | 3.7107E-14 | -1.7379E-17 | 2.854E-21 | 2.5736E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | table header |
| image | distance from the last surface to the paraxial image | magnification -0.061 | 0 | mm | 1 | printed | table: the last surface is the phosphor |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: calculated from the printed magnification. The light is traced from the screen to
  the tube, as the table is printed.
- The paraxial image lies 0.034 behind the phosphor, the best focus for the full aperture a little
  closer (focal length 100).
- The table was read by an AI from the text of the patent and traced before it was taken.
