# Projection lens for a television tube, 74.8 mm, F/0.98

- lens: US5329363A/table-3
- source: US5329363A
- example: Table 3, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 74.8006
- f_number: 0.9844
- half_field_deg: 39.9
- magnification: -0.1073
- wavelength_um: 0.54607
- reading: AI

## Description

A lens for projection television, by U.S. Precision Lens, from the patent "Projection lens systems
having reduced spherochromatism". It throws the picture of a bright one-color tube on a large
screen. A weak front lens with aspheres corrects the errors of the wide beam, the lenses in the
middle do the work, and a strong negative lens stands at the tube. The first lens is of styrene,
which spreads the colors more than acrylic, and this keeps the sharpness equal for red and blue. The
table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 764.6548 from surface 1.
- Stop: not given in the text. Use surface 10. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.9832 | 8 | 1.59495 / 30.7 | asphere |
| 2 | 109.398 | 12.46327 | air | asphere |
| 3 | -95.4922 | 8 | 1.49354 / 57.3 | asphere |
| 4 | -101.8439 | 1 | air | asphere |
| 5 | 75.6 | 20 | 1.64129 / 55.2 |  |
| 6 | -550 | 1 | air |  |
| 7 | 230.0433 | 13 | 1.49354 / 57.3 | asphere |
| 8 | -819.8896 | 10.83765 | air | asphere |
| 9 | 42826.0128 | 8 | 1.53111 / 46.5 | asphere |
| 10 | -123.6317 | 25.43539 | air | asphere |
| 11 | -43.9737 | 4 | 1.53111 / 46.5 | asphere |
| 12 | -42.7 | 9 | 1.43300 / 50.0 | cooling liquid |
| 13 | infinity | 14.6 | 1.56600 / 50.0 | glass of the tube |
| 14 | -350 | -0.00012 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -9.4237E-07 | -5.4767E-10 | 4.4764E-14 | 1.575E-17 | 2.922E-21 | 4.2365E-24 |
| 2 | 0 | -3.42E-07 | -1.7914E-11 | -6.4461E-13 | 1.1749E-15 | -6.5621E-19 | 1.2916E-22 |
| 3 | 0 | 1.2097E-06 | 8.3622E-10 | -8.881E-14 | 1.4333E-17 | -1.504E-20 | -3.6486E-23 |
| 4 | 0 | 1.8497E-06 | 2.6152E-10 | 4.1623E-13 | -3.0301E-16 | -4.8279E-20 | 2.1159E-23 |
| 7 | 0 | 1.7496E-06 | 7.201E-10 | -2.4935E-13 | 2.4966E-17 | 1.0414E-19 | -2.1502E-23 |
| 8 | 0 | 4.6071E-07 | 3.2424E-10 | 2.189E-13 | -1.28E-16 | 1.763E-20 | 2.0723E-24 |
| 9 | 0 | -1.2725E-06 | -4.2816E-09 | 1.0264E-11 | -1.5215E-14 | 1.0957E-17 | -2.7302E-21 |
| 10 | 0 | -1.0439E-06 | 1.7912E-09 | -5.7694E-12 | 8.9055E-15 | -6.8118E-18 | 2.4464E-21 |
| 11 | 0 | -6.614E-06 | 1.5058E-08 | -2.8025E-11 | 2.7886E-14 | -1.3928E-17 | 2.4787E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 74.8006 | mm | 0.1496012 | printed | Table 3 |
| magnification | magnification |  | -0.1073 |  | 0.000429 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- F-number: the patent prints the working F-number for the close screen, 1.09. Here it is divided by
  1 + magnification, which gives the F-number for a far object.
- Object distance: not printed. It follows from the printed magnification.
- The last distance of the table is the best place for the picture, a little off the paraxial focus.
  So the paraxial image distance is compared only where both are close, with a tolerance for that.
- The table was read by an AI from the text of the patent and traced before it was taken.
