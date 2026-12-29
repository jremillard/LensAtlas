# Projection television lens, 100 mm F/1.3, embodiment 3

- lens: US4530575A/embodiment-3
- source: US4530575A
- example: Embodiment 3, Table 3, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 1.3
- magnification: -0.067
- wavelength_um: 0.5876
- reading: AI

## Description

A very fast lens for a television that throws the picture of a small tube on a large screen, by
Minolta. It has five lenses: glass lenses for the main power, so that heat hardly changes the focus,
and plastic lenses with aspheric surfaces for sharpness. The patent gives the dimensions for a focal
length of 100.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The aspheric terms C_1 to C_8 of the patent are A2 to A16 here. The curvature at the axis is 1/R +
  2 × A2.

## System

- Object at a distance of 1700.98 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.71 | 21.7 | 1.589/61.1 |  |
| 2 | infinity | 0.1 | air |  |
| 3 | 71.67 | 18.1 | 1.491/57.8 | asphere |
| 4 | -131.27 | 1.8 | 1.592/30.9 |  |
| 5 | 74.64 | 45.7 | air | asphere |
| 6 | 97.55 | 15.8 | 1.589/61.1 |  |
| 7 | -135 | 32.4 | air |  |
| 8 | infinity | 1.9 | 1.491/57.8 | asphere |
| 9 | infinity | 3.1 | air |  |
| 10 | infinity | 4.2 | 1.536/50.7 | face plate of the tube |
| 11 | infinity | 0 | air | phosphor, inner side of the tube face |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -3.7574E-04 | -2.9758E-07 | -1.4928E-10 | -2.4235E-14 | -3.5727E-19 | -9.8531E-22 | 2.9617E-26 | -1.6784E-30 |
| 5 | 0 | 2.0962E-03 | 5.759E-07 | 1.0025E-10 | 1.4617E-14 | -3.1816E-19 | -1.632E-21 | -3.6318E-24 | 5.1274E-29 |
| 8 | 0 | -1.7554E-02 | 8.5381E-06 | -4.7541E-09 | -1.4242E-12 | 1.8952E-15 | 4.5919E-19 | -7.0795E-22 | 1.4766E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | table header |
| image | distance from the last surface to the paraxial image | magnification -0.067 | 0 | mm | 1 | printed | table: the last surface is the phosphor |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: calculated from the printed magnification. The light is traced from the screen to
  the tube, as the table is printed.
- The paraxial image lies 0.56 behind the phosphor, the best focus for the full aperture a little
  closer (focal length 100).
- The table was read by an AI from the text of the patent and traced before it was taken.
