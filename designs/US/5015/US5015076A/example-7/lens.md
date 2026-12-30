# Projection television lens, 8 lenses, F/1.2, f = 136.03 mm

- lens: US5015076A/example-7
- source: US5015076A
- example: example 7, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 136.03
- f_number: 1.2
- half_field_deg: 20.28
- magnification: -0.1449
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

- Object at a distance of 1108.2 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.28 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 212.021 | 14.5 | 1.71641 / 53.9 |  |
| 2 | -1140.618 | 1 | air |  |
| 3 | 85.305 | 15 | 1.69686 / 53.2 |  |
| 4 | 173.34 | 10.5 | air |  |
| 5 | infinity | 4 | 1.7049 / 30.1 |  |
| 6 | 77.595 | 56 | air |  |
| 7 | 92.547 | 26 | 1.59161 / 61.3 |  |
| 8 | -121.6 | 3.5 | 1.62443 / 36.3 |  |
| 9 | -274.568 | 35.8 | air |  |
| 10 | 1151.15 | 6.5 | 1.49425 / 55 | asphere |
| 11 | -233.153 | 23.73 | air | asphere |
| 12 | -95.121 | 7 | 1.49425 / 55 | asphere |
| 13 | -100.986 | 6.5 | air | asphere |
| 14 | -71.996 | 3.2 | 1.62443 / 36.3 |  |
| 15 | infinity | 20.8 | 1.41 | cooling liquid |
| 16 | infinity | 7 | 1.5423 | tube glass |
| 17 | infinity | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | -7.3581E-07 | -3.655E-11 | 9.8494E-15 | -1.6146E-18 |
| 11 | 0 | -2.3397E-07 | 4.3022E-11 | 5.1789E-14 | -3.6507E-18 |
| 12 | 0.40154 | 2.7161E-07 | -4.9434E-11 | 7.7199E-14 | -2.7088E-17 |
| 13 | 1.705 | -8.7902E-08 | -1.3213E-11 | 1.3403E-15 | 8.3676E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 136.03 | mm | 0.544 | printed | example 7 in text.md |
| magnification | magnification |  | -0.1449 |  | 0.00058 | printed | example 7 in text.md |
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 0.57 | printed | example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The magnification is printed from the tube to the screen, 6.9 times.
- The distance of the screen is not printed. It is calculated from the printed magnification.
- The paraxial image lies 0.44 mm behind the phosphor.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Index: the patent says that the index is at the d line, but 4 of the 6 materials are known glasses
  or plastics that have this index at 543 nm, and none fits the d line. So the line named in the
  patent is probably wrong. It is kept here as printed.
