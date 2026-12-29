# Projection television lens, 7 lenses, F/1.2, f = 136.04 mm

- lens: US5015076A/example-5
- source: US5015076A
- example: example 5, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 136.04
- f_number: 1.2
- half_field_deg: 21.64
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

- Object at a distance of 1256.1 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.64 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 189.391 | 13 | 1.72391 / 43.7 |  |
| 2 | -8102.491 | 2.2 | air |  |
| 3 | 80.81 | 15.28 | 1.69661 / 53.2 |  |
| 4 | 180.905 | 7.01 | air |  |
| 5 | 1321.456 | 4.38 | 1.73429 / 28.5 |  |
| 6 | 73.787 | 49.91 | air |  |
| 7 | 95.211 | 27 | 1.60548 / 60.7 |  |
| 8 | -176.262 | 7.86 | air |  |
| 9 | -170.556 | 3.5 | 1.58975 / 30 | asphere |
| 10 | -615.824 | 35.97 | air |  |
| 11 | 370.742 | 5 | 1.4941 / 57 | asphere |
| 12 | -326.152 | 30.46 | air | asphere |
| 13 | -60.847 | 3.5 | 1.58975 / 30 | asphere |
| 14 | -90 | 15.99 | 1.41 | cooling liquid |
| 15 | infinity | 7 | 1.54212 | tube glass |
| 16 | infinity | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | -0.316 | -8.83784E-09 | -2.4081E-13 | -2.3639E-18 | -1.09501E-21 |
| 11 | 0 | -4.90017E-07 | -1.00924E-10 | -2.63563E-15 | -8.40265E-18 |
| 12 | 0 | -6.19209E-08 | 1.21883E-11 | -3.59893E-15 | 8.93348E-18 |
| 13 | -0.663848 | 2.84077E-07 | -5.70865E-11 | 6.52601E-14 | -1.3889E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 136.04 | mm | 0.544 | printed | example 5 in text.md |
| magnification | magnification |  | -0.125268 |  | 0.000501 | printed | example 5 in text.md |
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 0.05 | printed | example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance of the screen is not printed. It is calculated from the printed magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
