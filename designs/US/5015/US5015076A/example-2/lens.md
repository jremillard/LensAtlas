# Projection television lens, 7 lenses, F/1.2, f = 136.07 mm

- lens: US5015076A/example-2
- source: US5015076A
- example: example 2, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 136.07
- f_number: 1.2
- half_field_deg: 21.92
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

- Object at a distance of 1259.5 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.92 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 197.713 | 13 | 1.72391 / 43.7 |  |
| 2 | 33089.8 | 0.98 | air |  |
| 3 | 82.68 | 15.28 | 1.69661 / 53.2 |  |
| 4 | 195.221 | 7.01 | air |  |
| 5 | 1493.969 | 4.38 | 1.73429 / 28.5 |  |
| 6 | 75.281 | 53.01 | air |  |
| 7 | 96.073 | 27 | 1.60548 / 60.7 |  |
| 8 | -181.754 | 8.25 | air |  |
| 9 | -164.115 | 3.5 | 1.58975 / 30 |  |
| 10 | -430.011 | 34.95 | air |  |
| 11 | 407.333 | 5 | 1.4941 / 57 | asphere |
| 12 | -349.353 | 33.82 | air | asphere |
| 13 | -74.735 | 3.5 | 1.58975 / 30 | asphere |
| 14 | infinity | 15.99 | 1.41 | cooling liquid |
| 15 | infinity | 7 | 1.54212 | tube glass |
| 16 | infinity | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 11 | 0 | 0 | -4.18903E-07 | -7.3815E-11 | -1.21502E-14 | -9.43177E-18 |
| 12 | 0 | 0 | 3.29803E-08 | 1.11107E-11 | 1.28598E-15 | 2.31801E-18 |
| 13 | -0.542427 | 1.02948E-11 | 5.05489E-08 | 0 | 6.56394E-14 | -1.46357E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 136.07 | mm | 0.544 | printed | example 2 in text.md |
| magnification | magnification |  | -0.125268 |  | 0.000501 | printed | example 2 in text.md |
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 0.41 | printed | example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance of the screen is not printed. It is calculated from the printed magnification.
- The paraxial image lies 0.31 mm behind the phosphor.
- The table was read by an AI from the text of the patent and traced before it was taken.
