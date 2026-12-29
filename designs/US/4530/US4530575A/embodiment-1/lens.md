# Projection television lens, 100 mm F/1.3, embodiment 1

- lens: US4530575A/embodiment-1
- source: US4530575A
- example: Embodiment 1, Table 1, in text.md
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

- Object at a distance of 1740.488 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.55 | 19.7 | 1.517/64.1 |  |
| 2 | 1926.62 | 0.9 | air |  |
| 3 | 62.7 | 19.6 | 1.491/57.8 | asphere |
| 4 | -107.96 | 2.9 | 1.592/30.9 |  |
| 5 | 66.41 | 45.8 | air | asphere |
| 6 | 84.99 | 12.8 | 1.589/61.1 |  |
| 7 | -171.71 | 29.7 | air |  |
| 8 | infinity | 2.8 | 1.491/57.8 | asphere |
| 9 | 346.16 | 3.1 | air |  |
| 10 | 368.34 | 4.2 | 1.536/50.7 | face plate of the tube |
| 11 | 304.7 | 0 | air | phosphor, inner side of the tube face |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 1.9007E-04 | 8.8656E-09 | -9.9556E-12 | 6.2736E-15 | 5.5916E-19 | 2.7606E-21 | 3.6815E-26 | -1.3897E-30 |
| 5 | 0 | 1.3636E-03 | 7.3412E-07 | 4.0434E-10 | -1.5449E-15 | -4.3637E-19 | -1.7676E-21 | -6.8839E-26 | -2.416E-30 |
| 8 | 0 | -2.002E-02 | 9.325E-06 | -4.8121E-09 | -1.3343E-12 | 1.9717E-15 | 5.6207E-19 | -9.461E-22 | 2.3969E-25 |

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
- The paraxial image lies 0.63 behind the phosphor, the best focus for the full aperture a little
  closer (focal length 100).
- The table was read by an AI from the text of the patent and traced before it was taken.
