# Projection television lens, 100 mm F/1.09, embodiment 4

- lens: US4875763A/embodiment-4
- source: US4875763A
- example: Embodiment 4, Table 4, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 1.09
- half_field_deg: 31.5
- magnification: -0.134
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

- Object at a distance of 889.0901 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94.09 | 20.05 | 1.491/57.8 | asphere |
| 2 | 554.74 | 11.61 | air |  |
| 3 | 105.92 | 7.68 | 1.491/57.8 |  |
| 4 | 100.85 | 25.25 | air |  |
| 5 | 138.71 | 20.94 | 1.620/60.3 |  |
| 6 | -131.5 | 53.55 | air |  |
| 7 | -47.89 | 4.63 | 1.491/57.8 | asphere |
| 8 | infinity | 16.18 | 1.410/51.5 |  |
| 9 | infinity | 6.48 | 1.536/51.0 | face plate of the tube |
| 10 | infinity | 0 | air | phosphor, inner side of the tube face |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -3.5475E-07 | -3.2865E-11 | -2.9306E-14 | 7.3884E-18 | -1.2281E-21 |
| 7 | 0 | -1.8152E-06 | 3.0577E-09 | -2.71E-12 | 1.103E-15 | -1.0793E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | table header |
| image | distance from the last surface to the paraxial image | magnification -0.134 | 0 | mm | 1 | printed | table: the last surface is the phosphor |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space between the lens and the tube is filled with a liquid of index 1.410 to avoid
  reflections.
- Misprint: the patent prints +0.32865E-10 for A6 of surface 1. It is negative, as in embodiments 5
  and 6: then the rays meet within 0.6, else within 12.
- Object distance: calculated from the printed magnification. The light is traced from the screen to
  the tube, as the table is printed.
- The paraxial image lies 0.45 behind the phosphor, the best focus for the full aperture a little
  closer (focal length 100).
- The table was read by an AI from the text of the patent and traced before it was taken.
