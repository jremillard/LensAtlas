# Projection television lens, 100 mm F/1.6, example 2

- lens: US4577935A/example-2
- source: US4577935A
- example: Example 2, Table 2, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 1.6
- magnification: -0.15
- wavelength_um: 0.5876
- reading: AI

## Description

A very fast lens for a television that throws the picture of a small tube on a large screen, by
Minolta. It has only three plastic lenses with aspheric surfaces. The patent gives the dimensions
for a focal length of 100.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The aspheric terms C_1 to C_8 of the patent are A2 to A16 here. The curvature at the axis is 1/R +
  2 × A2.

## System

- Object at a distance of 816.2779 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 136.279 | 7 | 1.491/57.8 | asphere |
| 2 | infinity | 73 | air |  |
| 3 | 85.212 | 11.5 | 1.491/57.8 |  |
| 4 | -81.147 | 39.6 | air | asphere |
| 5 | infinity | 2 | 1.491/57.8 | asphere |
| 6 | infinity | 0.1 | air |  |
| 7 | infinity | 3.5 | 1.538/57.5 | glass plate |
| 8 | infinity | 19.30701 | air |  |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.7021E-03 | -2.9009E-07 | 1.88E-10 | -3.6794E-13 | 3.8242E-17 | 2.9165E-19 | -1.0342E-22 | -5.6336E-26 |
| 4 | 0 | 1.2588E-03 | 3.9162E-08 | 1.1306E-09 | -1.6892E-12 | 7.3467E-17 | 1.6012E-18 | -5.8335E-22 | -3.0312E-25 |
| 5 | 0 | -1.5349E-02 | -2.4396E-06 | 9.571E-09 | -1.4829E-11 | 6.4861E-15 | 2.8294E-18 | -1.4798E-21 | 1.7282E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | table header |
| magnification | magnification |  | -0.15 |  | 0.0006 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 7 and 8 are a flat glass plate that holds back X-rays.
- Object distance: calculated from the printed magnification. The light is traced from the screen to
  the tube, as the table is printed.
- Last thickness: calculated. The patent does not print the face plate of the tube.
- The table was read by an AI from the text of the patent and traced before it was taken.
