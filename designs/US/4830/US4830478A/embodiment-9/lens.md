# Projection television lens, 100 mm F/1.05, embodiment 9

- lens: US4830478A/embodiment-9
- source: US4830478A
- example: Embodiment 9, Table 9, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 1.05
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

- Object at a distance of 1513.968 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 77.36 | 14.87 | 1.491/57.8 | asphere |
| 2 | 155.39 | 14.84 | air | asphere |
| 3 | 111.03 | 11.03 | 1.620/60.3 |  |
| 4 | -1133.31 | 10.65 | air |  |
| 5 | 751.65 | 3.45 | 1.683/32.1 |  |
| 6 | 63.75 | 11.78 | air |  |
| 7 | 82.62 | 21.73 | 1.620/60.3 |  |
| 8 | -97.05 | 48.91 | air |  |
| 9 | -40.39 | 3.45 | 1.491/57.8 | asphere |
| 10 | infinity | 5.34 | air |  |
| 11 | infinity | 10.34 | 1.536/50.7 | face plate of the tube |
| 12 | infinity | 0 | air | phosphor, inner side of the tube face |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.1002E-07 | 1.1505E-10 | -1.0133E-13 | 0 | 0 | 0 | 0 |
| 2 | 0 | 5.8585E-07 | 1.3774E-10 | -8.0329E-14 | 0 | 0 | 0 | 0 |
| 9 | 0 | 4.871E-07 | 3.0672E-09 | -2.5403E-12 | 7.8804E-16 | 8.6092E-20 | 2.9169E-23 | 4.1738E-27 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | table header |
| image | distance from the last surface to the paraxial image | magnification -0.0735 | 0 | mm | 1 | printed | table: the last surface is the phosphor |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprints: the patent prints -155.39 for the radius of surface 2 and 18.84 for its thickness. With
  the minus sign the focal length would be 53. With +155.39 and 14.84 the focal length is 100.2 and
  the image lies on the phosphor, as in the other embodiments; with 18.84 the focal length would be
  100.9.
- Object distance: calculated from the printed magnification. The light is traced from the screen to
  the tube, as the table is printed.
- The paraxial image lies 0.12 behind the phosphor, the best focus for the full aperture a little
  closer (focal length 100).
- The table was read by an AI from the text of the patent and traced before it was taken.
