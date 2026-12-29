# Projection television lens, 100 mm F/1.05, embodiment 3

- lens: US4758074A/embodiment-3
- source: US4758074A
- example: Embodiment 3, Table 3, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 1.05
- magnification: -0.105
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

- Object at a distance of 1105.447 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.25 | 17.42 | 1.491/57.8 | asphere |
| 2 | -562.1 | 30.74 | air |  |
| 3 | 273.41 | 6.12 | 1.592/30.9 |  |
| 4 | 71.79 | 12.22 | air |  |
| 5 | 95 | 19.02 | 1.620/60.3 |  |
| 6 | -99.04 | 48.06 | air |  |
| 7 | -42.09 | 3.45 | 1.491/57.8 | asphere |
| 8 | infinity | 6.5 | air |  |
| 9 | infinity | 10.35 | 1.536/50.7 | face plate of the tube |
| 10 | infinity | 0 | air | phosphor, inner side of the tube face |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -4.5362E-07 | -1.2461E-10 | 9.068E-15 | 2.5549E-18 | -2.1343E-21 | 0 | 0 |
| 7 | 0 | 3.0306E-06 | -7.3998E-09 | 1.1411E-11 | -7.5355E-15 | 1.9755E-18 | 4.1446E-27 | 2.3725E-31 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | table header |
| image | distance from the last surface to the paraxial image | magnification -0.105 | 0 | mm | 1 | printed | table: the last surface is the phosphor |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: calculated from the printed magnification. The light is traced from the screen to
  the tube, as the table is printed.
- The paraxial image lies 0.48 behind the phosphor, the best focus for the full aperture a little
  closer (focal length 100).
- The table was read by an AI from the text of the patent and traced before it was taken.
