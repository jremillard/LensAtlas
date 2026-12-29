# Projection television lens, 100 mm F/1.05, example 4

- lens: US4577935A/example-4
- source: US4577935A
- example: Example 4, Table 4, in text.md
- type: projection lens
- elements: 4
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
Minolta. It has four lenses, one of glass, so that heat changes the focus less. The patent gives the
dimensions for a focal length of 100.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The aspheric terms C_1 to C_8 of the patent are A2 to A16 here. The curvature at the axis is 1/R +
  2 × A2.

## System

- Object at a distance of 971.5341 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 168.929 | 17.6 | 1.491/57.8 | asphere |
| 2 | infinity | 59.2 | air |  |
| 3 | 138.735 | 17.9 | 1.620/60.3 |  |
| 4 | -214.948 | 2 | 1.491/57.8 |  |
| 5 | -132.472 | 38.7 | air | asphere |
| 6 | infinity | 10.8 | 1.491/57.8 | asphere |
| 7 | infinity | 9.591834 | air |  |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 3.3122E-03 | -1.448E-07 | 7.6214E-11 | -5.7497E-14 | 4.6838E-18 | 4.8343E-21 | -8.0975E-25 | -1.3712E-28 |
| 5 | 0 | 1.7879E-04 | 3.9716E-08 | 4.6853E-11 | -1.94E-14 | 9.8969E-19 | 9.046E-21 | 5.0557E-25 | 2.6655E-29 |
| 6 | 0 | -1.2599E-02 | -3.5625E-06 | 1.0372E-08 | -1.3023E-11 | 6.4752E-15 | 2.4089E-19 | -1.1402E-21 | 2.2772E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | table header |
| magnification | magnification |  | -0.122 |  | 0.000488 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: calculated from the printed magnification. The light is traced from the screen to
  the tube, as the table is printed.
- Last thickness: calculated. The patent does not print the face plate of the tube.
- The table was read by an AI from the text of the patent and traced before it was taken.
