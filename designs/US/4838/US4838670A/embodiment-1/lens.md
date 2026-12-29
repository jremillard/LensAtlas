# Projection television lens, 5 lenses, F/1, f = 90 mm

- lens: US4838670A/embodiment-1
- source: US4838670A
- example: embodiment 1, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 90.0
- f_number: 1.0
- half_field_deg: 30.1
- magnification: -0.125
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
- Refractive index is for green light (546.1 nm for the glass lens group in the middle, 543 nm for the others); the Abbe number as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 845.18 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100 | 15 | 1.49425 / 55 | asphere |
| 2 | -212.048 | 16.09 | air | asphere |
| 3 | -354.442 | 3.5 | 1.5713 / 33.7 | asphere |
| 4 | 88.851 | 5.4 | air |  |
| 5 | 101.213 | 28 | 1.59162 / 61 |  |
| 6 | -110.245 | 1 | air |  |
| 7 | 267.937 | 13 | 1.49425 / 55 |  |
| 8 | -189.914 | 44.1 | air | asphere |
| 9 | -42.093 | 3.5 | 1.49425 / 55 | asphere |
| 10 | infinity | 13 | 1.4119 | cooling liquid |
| 11 | infinity | 11.5 | 1.5423 | tube glass |
| 12 | infinity | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -9.60725E-07 | -6.56669E-10 | 3.31164E-14 | 0 |
| 2 | 0 | -5.4827E-07 | -1.78502E-10 | -1.40921E-14 | 0 |
| 3 | 0 | -1.07686E-07 | 3.94051E-10 | -1.07111E-13 | 0 |
| 8 | 0 | -1E-07 | -1.74224E-10 | 3.31455E-14 | 0 |
| 9 | -4.06477 | -7.81899E-06 | 3.68424E-09 | -1.72102E-12 | 2.89531E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 90 | mm | 0.36 | printed | embodiment 1 in text.md |
| magnification | magnification |  | -0.125 |  | 0.0005 | printed | embodiment 1 in text.md |
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 0.31 | printed | embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance of the screen is not printed. It is calculated from the printed magnification.
- The paraxial image lies 0.24 mm behind the phosphor.
- The table was read by an AI from the text of the patent and traced before it was taken.
