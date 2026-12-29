# Projection television lens, 100 mm F/1.04, embodiment 5

- lens: US4875763A/embodiment-5
- source: US4875763A
- example: Embodiment 5, Table 5, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 1.04
- half_field_deg: 35.5
- magnification: -0.126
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

- Object at a distance of 932.2878 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 110.68 | 18.1 | 1.491/57.8 | asphere |
| 2 | 487.74 | 11.6 | air |  |
| 3 | 108.21 | 8.61 | 1.491/57.8 |  |
| 4 | 90.33 | 22.15 | air |  |
| 5 | 149.03 | 20.96 | 1.620/60.3 |  |
| 6 | -116.3 | 70.68 | air |  |
| 7 | -55.86 | 4.56 | 1.491/57.8 | asphere |
| 8 | infinity | 8.01 | 1.410/51.5 |  |
| 9 | infinity | 6.38 | 1.536/50.7 | face plate of the tube |
| 10 | infinity | 0 | air | phosphor, inner side of the tube face |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -4.2084E-07 | -2.7029E-11 | -3.6641E-14 | 1.0107E-17 | -1.6601E-21 |
| 7 | 0 | -3.9019E-06 | 3.7529E-09 | -2.1798E-12 | 6.3317E-16 | -6.1533E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | table header |
| image | distance from the last surface to the paraxial image | magnification -0.126 | 0 | mm | 1 | printed | table: the last surface is the phosphor |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space between the lens and the tube is filled with a liquid of index 1.410 to avoid
  reflections.
- Object distance: calculated from the printed magnification. The light is traced from the screen to
  the tube, as the table is printed.
- The paraxial image lies 0.39 behind the phosphor, the best focus for the full aperture a little
  closer (focal length 100).
- The table was read by an AI from the text of the patent and traced before it was taken.
