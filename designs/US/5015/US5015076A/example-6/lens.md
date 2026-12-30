# Projection television lens, 8 lenses, F/1.2, f = 136.04 mm

- lens: US5015076A/example-6
- source: US5015076A
- example: example 6, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 136.04
- f_number: 1.2
- half_field_deg: 21.08
- magnification: -0.1575
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a projection television, by Konica. It throws the picture of a small, very bright picture
tube onto a large screen; a set has three of them, for red, green and blue. Glass lenses carry most
of the power, and plastic lenses with aspheric surfaces correct the picture. A liquid between the
last lens and the tube cools the tube. The table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1042.3 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.08 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 222.41 | 13 | 1.69686 / 53.2 |  |
| 2 | -1164.46 | 1 | air |  |
| 3 | 75.059 | 15.3 | 1.69686 / 53.2 |  |
| 4 | 170.733 | 8 | air |  |
| 5 | 1943.904 | 4.5 | 1.7049 / 30.1 |  |
| 6 | 66.589 | 47.55 | air |  |
| 7 | 98.372 | 27 | 1.59161 / 61.3 |  |
| 8 | -142.271 | 8.25 | air |  |
| 9 | -145.689 | 3.5 | 1.62443 / 36.3 |  |
| 10 | -386.033 | 35 | air |  |
| 11 | -7268.357 | 7 | 1.49425 / 55 | asphere |
| 12 | -130.565 | 21.05 | air | asphere |
| 13 | -67.941 | 3.5 | 1.49425 / 55 | asphere |
| 14 | -91.631 | 10 | air | asphere |
| 15 | -88.576 | 3 | 1.62443 / 36.3 |  |
| 16 | infinity | 20.8 | 1.41 | cooling liquid |
| 17 | infinity | 7 | 1.5423 | tube glass |
| 18 | infinity | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -7.81559E-07 | 7.0223E-12 | -4.5705E-15 | -1.52311E-18 |
| 12 | 0 | -2.62554E-07 | 1.07062E-10 | 3.82736E-14 | -2.92188E-18 |
| 13 | -0.271719 | 3.24894E-07 | -2.84276E-11 | 7.41442E-14 | -2.9058E-17 |
| 14 | 1.31856 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 136.04 | mm | 0.544 | printed | example 6 in text.md |
| magnification | magnification |  | -0.1575 |  | 0.00063 | printed | example 6 in text.md |
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 0.05 | printed | example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The magnification is printed from the tube to the screen, 6.35 times.
- The distance of the screen is not printed. It is calculated from the printed magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Index: the patent says that the index is at the d line, but 3 of the 5 materials are known glasses
  or plastics that have this index at 543 nm, and none fits the d line. So the line named in the
  patent is probably wrong. It is kept here as printed.
