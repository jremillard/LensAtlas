# Projection television lens, 7 lenses, F/1.2, f = 136.16 mm

- lens: US5015076A/example-3
- source: US5015076A
- example: example 3, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 136.16
- f_number: 1.2
- half_field_deg: 21.7
- magnification: -0.125268
- wavelength_um: 0.5461
- reading: AI

## Description

A lens for a projection television, by Konica. It throws the picture of a small, very bright picture
tube onto a large screen; a set has three of them, for red, green and blue. Glass lenses carry most
of the power, and plastic lenses with aspheric surfaces correct the picture. A liquid between the
last lens and the tube cools the tube. The table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1262.1 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 180.332 | 15 | 1.72391 / 43.4 |  |
| 2 | 879.973 | 0.3 | air |  |
| 3 | 89.312 | 15.28 | 1.69661 / 53 |  |
| 4 | 284.319 | 7.01 | air |  |
| 5 | -5553.78 | 4.38 | 1.73429 / 28.2 |  |
| 6 | 78.754 | 48.87 | air |  |
| 7 | 95.133 | 27.63 | 1.60548 / 60.5 |  |
| 8 | -187.531 | 7.13 | air |  |
| 9 | -177.907 | 3.5 | 1.62409 / 36 |  |
| 10 | -369.324 | 24.75 | air |  |
| 11 | 595.202 | 30 | 1.4941 / 57 | asphere |
| 12 | -243.032 | 28.48 | air |  |
| 13 | -70.293 | 3.5 | 1.58975 / 30 | asphere |
| 14 | infinity | 8.41 | air | cooling liquid |
| 15 | infinity | 16.62 | 1.54212 | tube glass |
| 16 | infinity | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -3.59649E-07 | -5.16003E-11 | -6.27843E-15 | -4.04854E-18 |
| 13 | -0.26266 | -1.8212E-07 | 3.40875E-11 | 2.79964E-14 | -1.46647E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 136.16 | mm | 0.545 | printed | example 3 in text.md |
| magnification | magnification |  | -0.125268 |  | 0.000501 | printed | example 3 in text.md |
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 0.05 | printed | example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance of the screen is not printed. It is calculated from the printed magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
