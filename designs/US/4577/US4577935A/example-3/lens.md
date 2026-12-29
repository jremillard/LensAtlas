# Projection television lens, 100 mm F/1.05, example 3

- lens: US4577935A/example-3
- source: US4577935A
- example: Example 3, Table 3, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 1.05
- magnification: -0.122
- wavelength_um: 0.5876
- reading: AI

## Description

A very fast lens for a television that throws the picture of a small tube on a large screen, by
Minolta. It has three lenses, the middle one of glass, so that heat changes the focus less. The
patent gives the dimensions for a focal length of 100.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The aspheric terms C_1 to C_8 of the patent are A2 to A16 here. The curvature at the axis is 1/R +
  2 × A2.

## System

- Object at a distance of 950.9437 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 144.076 | 18.1 | 1.491/57.8 | asphere |
| 2 | infinity | 61.8 | air |  |
| 3 | 119.539 | 15.8 | 1.620/60.3 |  |
| 4 | -150.091 | 36.8 | air |  |
| 5 | infinity | 9.1 | 1.491/57.8 | asphere |
| 6 | infinity | 13.40252 | air |  |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.6208E-03 | -2.2078E-07 | 1.1738E-10 | -7.0595E-14 | -5.2317E-20 | 5.7586E-21 | -6.0807E-25 | -9.8529E-29 |
| 5 | 0 | -1.1508E-02 | -3.8763E-06 | 9.377E-09 | -1.1151E-11 | 4.5873E-15 | 7.807E-19 | -8.2634E-22 | 7.6309E-26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | table header |
| magnification | magnification |  | -0.122 |  | 0.000488 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Claim 6 prints -144.076 for the radius of surface 1. Table 3 has 144.076, which gives the printed
  focal length.
- Object distance: calculated from the printed magnification. The light is traced from the screen to
  the tube, as the table is printed.
- Last thickness: calculated. The patent does not print the face plate of the tube.
- The table was read by an AI from the text of the patent and traced before it was taken.
