# Projection television lens, 100 mm F/1.05, embodiment 10

- lens: US4830478A/embodiment-10
- source: US4830478A
- example: Embodiment 10, Table 10, in text.md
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

- Object at a distance of 1512.109 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.26 | 14.82 | 1.491/57.8 | asphere |
| 2 | 149.49 | 15.08 | air | asphere |
| 3 | 112.53 | 10.99 | 1.620/60.2 |  |
| 4 | -753.53 | 10.58 | air |  |
| 5 | 1120.71 | 3.43 | 1.673/32.2 |  |
| 6 | 63.99 | 11.82 | air |  |
| 7 | 83.05 | 21.77 | 1.620/60.3 |  |
| 8 | -96.77 | 48.6 | air |  |
| 9 | -40.44 | 3.43 | 1.491/57.8 | asphere |
| 10 | infinity | 5.47 | air |  |
| 11 | infinity | 10.3 | 1.536/50.7 | face plate of the tube |
| 12 | infinity | 0 | air | phosphor, inner side of the tube face |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.1405E-07 | 1.21E-10 | -1.0955E-13 | 0 | 0 | 0 | 0 |
| 2 | 0 | 6.0573E-07 | 1.3943E-10 | -8.7685E-14 | 0 | 0 | 0 | 0 |
| 9 | 0 | 5.5773E-07 | 3.1334E-09 | -2.6303E-12 | 8.1319E-16 | 8.9559E-20 | 3.0685E-23 | 4.4281E-27 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | table header |
| image | distance from the last surface to the paraxial image | magnification -0.0735 | 0 | mm | 1 | printed | table: the last surface is the phosphor |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the patent prints 72.26 for the radius of surface 1. This gives a focal length of 95.
  With 76.26, one changed digit, both the focal length and the image on the phosphor are right. No
  other single number does this.
- Object distance: calculated from the printed magnification. The light is traced from the screen to
  the tube, as the table is printed.
- The paraxial image lies 0.074 behind the phosphor, the best focus for the full aperture a little
  closer (focal length 100).
- The table was read by an AI from the text of the patent and traced before it was taken.
