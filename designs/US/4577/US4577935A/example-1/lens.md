# Projection television lens, 100 mm F/1.1, example 1

- lens: US4577935A/example-1
- source: US4577935A
- example: Example 1, Table 1, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 1.1
- magnification: -0.125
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

- Object at a distance of 931.697 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 119.621 | 16.3 | 1.491/57.8 | asphere |
| 2 | infinity | 53.7 | air |  |
| 3 | infinity | 5 | 1.538/57.5 |  |
| 4 | infinity | 7.2 | air |  |
| 5 | 96.436 | 16.9 | 1.491/57.8 |  |
| 6 | -80.701 | 39.6 | air | asphere |
| 7 | infinity | 5 | 1.491/57.8 | asphere |
| 8 | infinity | 16.30041 | air |  |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.2926E-03 | -2.5748E-07 | 4.9598E-11 | -4.3105E-14 | -4.0561E-19 | 3.1034E-21 | -3.984E-25 | -3.7078E-29 |
| 6 | 0 | 1.2343E-03 | 5.3314E-07 | 3.8556E-12 | -5.1567E-14 | -2.2347E-18 | 6.3548E-21 | 2.2841E-24 | 2.5831E-28 |
| 7 | 0 | -1.2265E-02 | -5.4747E-06 | 1.4821E-08 | -1.6228E-11 | 6.2424E-15 | 1.232E-18 | -1.3634E-21 | 2.1455E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | table header |
| magnification | magnification |  | -0.125 |  | 0.0005 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 3 and 4 are a flat glass plate in the middle of the lens that holds back X-rays.
- Object distance: calculated from the printed magnification. The light is traced from the screen to
  the tube, as the table is printed.
- Last thickness: calculated. The patent does not print the face plate of the tube.
- The table was read by an AI from the text of the patent and traced before it was taken.
