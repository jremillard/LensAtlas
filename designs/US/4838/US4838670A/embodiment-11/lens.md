# Projection television lens, 5 lenses, F/1.04, f = 86.5 mm

- lens: US4838670A/embodiment-11
- source: US4838670A
- example: embodiment 11, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 86.5
- f_number: 1.04
- half_field_deg: 34.35
- magnification: -0.12987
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

- Object at a distance of 814.31 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61 | 17 | 1.49425 / 55 | asphere |
| 2 | 419.078 | 19.13 | air | asphere |
| 3 | -344.842 | 3.5 | 1.5713 / 34 | asphere |
| 4 | 170.927 | 7.31 | air | asphere |
| 5 | 120.221 | 25 | 1.59162 / 61 |  |
| 6 | -75.663 | 5 | air |  |
| 7 | -523.579 | 8 | 1.49425 / 55 | asphere |
| 8 | -399.262 | 41.61 | air | asphere |
| 9 | -31.716 | 3.5 | 1.49425 / 55 | asphere |
| 10 | -50 | 6.02 | 1.44566 | cooling liquid |
| 11 | infinity | 10.3 | 1.5423 | tube glass |
| 12 | infinity | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.463767 | -2.67692E-07 | 4.50497E-11 | 5.99154E-14 | -2.75249E-17 |
| 2 | 47.9187 | 2.99893E-07 | 3.49031E-11 | 8.65005E-14 | -8.97924E-17 |
| 3 | 41.1344 | -1.9593E-06 | -2.12492E-10 | -2.53631E-13 | 1.4568E-16 |
| 4 | -18.6096 | -4.59015E-07 | -1.94166E-10 | 1.36104E-13 | 1.00494E-16 |
| 7 | 129.513 | -2.21395E-07 | -3.6665E-10 | -1.85503E-14 | -2.76734E-17 |
| 8 | 67.759 | -1.7917E-07 | -3.79628E-10 | -4.20785E-14 | -3.71271E-18 |
| 9 | -3.59387 | -7.76101E-06 | 4.16389E-09 | -2.07487E-12 | 3.52266E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 86.5 | mm | 0.346 | printed | embodiment 11 in text.md |
| magnification | magnification |  | -0.12987 |  | 0.000519 | printed | embodiment 11 in text.md |
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 0.57 | printed | embodiment 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance of the screen is not printed. It is calculated from the printed magnification.
- The paraxial image lies 0.44 mm in front of the phosphor.
- The table was read by an AI from the text of the patent and traced before it was taken.
