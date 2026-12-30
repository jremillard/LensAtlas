# Projection television lens, 8 lenses, F/1.2, f = 136.01 mm

- lens: US5015076A/example-8
- source: US5015076A
- example: example 8, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 136.01
- f_number: 1.2
- half_field_deg: 20.9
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

- Object at a distance of 1042.7 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 192.317 | 14 | 1.71641 / 53.9 |  |
| 2 | -1893.531 | 1 | air |  |
| 3 | 82.736 | 15 | 1.69686 / 53.2 |  |
| 4 | 174.442 | 8.5 | air |  |
| 5 | 2117.169 | 4.5 | 1.7049 / 30.1 |  |
| 6 | 74.059 | 56 | air |  |
| 7 | 96.682 | 23 | 1.59161 / 61.3 |  |
| 8 | -136.337 | 1.2 | air |  |
| 9 | -134.911 | 3.5 | 1.62443 / 36.3 |  |
| 10 | -284.008 | 42.26 | air |  |
| 11 | 3693.241 | 7 | 1.49425 / 55 | asphere |
| 12 | -186.46 | 20.49 | air | asphere |
| 13 | -78.2 | 7 | 1.49425 / 55 | asphere |
| 14 | -85.41 | 5 | air | asphere |
| 15 | -71.409 | 3 | 1.62443 / 36.3 |  |
| 16 | infinity | 20.8 | 1.41 | cooling liquid |
| 17 | infinity | 7 | 1.5423 | tube glass |
| 18 | infinity | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -8.06844E-07 | -3.87241E-13 | -3.18224E-15 | -1.51116E-18 |
| 12 | 0 | -2.96426E-07 | 1.03691E-10 | 3.70839E-14 | -2.93265E-18 |
| 13 | -0.397428 | 3.29946E-07 | -4.53491E-11 | 7.43436E-14 | -2.90521E-17 |
| 14 | 1.12002 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 136.01 | mm | 0.544 | printed | example 8 in text.md |
| magnification | magnification |  | -0.1575 |  | 0.00063 | printed | example 8 in text.md |
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 0.05 | printed | example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The magnification is printed from the tube to the screen, 6.35 times.
- The distance of the screen is not printed. It is calculated from the printed magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Index: the patent says that the index is at the d line, but 4 of the 6 materials are known glasses
  or plastics that have this index at 543 nm, and none fits the d line. So the line named in the
  patent is probably wrong. It is kept here as printed.
