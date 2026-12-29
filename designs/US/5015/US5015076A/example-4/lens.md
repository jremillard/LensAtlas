# Projection television lens, 7 lenses, F/1.2, f = 136.18 mm

- lens: US5015076A/example-4
- source: US5015076A
- example: example 4, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 136.18
- f_number: 1.2
- half_field_deg: 23.18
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

- Object at a distance of 1249.9 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.18 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 182.866 | 15 | 1.72391 / 43.4 |  |
| 2 | -4414.347 | 0.41 | air |  |
| 3 | 96.423 | 15.28 | 1.69661 / 53 |  |
| 4 | 289.896 | 7.01 | air |  |
| 5 | -3000 | 4.38 | 1.73429 / 28.2 |  |
| 6 | 79.552 | 66.5 | air |  |
| 7 | 117.37 | 25.44 | 1.60548 / 60.5 |  |
| 8 | -155.853 | 1.06 | air |  |
| 9 | -166.538 | 3.68 | 1.62409 / 36 |  |
| 10 | -347.184 | 25.92 | air |  |
| 11 | 172.816 | 29.58 | 1.51825 / 63.9 |  |
| 12 | -521.651 | 29.44 | air |  |
| 13 | -59.855 | 5.32 | 1.58975 / 30 | asphere |
| 14 | infinity | 8.41 | air | cooling liquid |
| 15 | infinity | 16.13 | 1.54212 | tube glass |
| 16 | infinity | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -0.331488 | 8.39622E-08 | 5.93244E-11 | 3.13441E-15 | 3.91019E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 136.18 | mm | 0.545 | printed | example 4 in text.md |
| magnification | magnification |  | -0.125268 |  | 0.000501 | printed | example 4 in text.md |
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 0.05 | printed | example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance of the screen is not printed. It is calculated from the printed magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
