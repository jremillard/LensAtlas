# Projection lens for a television tube, 66.31 mm, F/1

- lens: US5329363A/table-5
- source: US5329363A
- example: Table 5, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: see the table
- f_number: see the table
- half_field_deg: see the table
- magnification: see the table
- wavelength_um: 0.54607
- reading: AI

## Description

A lens for projection television, by U.S. Precision Lens, from the patent "Projection lens systems
having reduced spherochromatism". It throws the picture of a bright one-color tube on a large
screen. A weak front lens with aspheres corrects the errors of the wide beam, the lenses in the
middle do the work, and a strong negative lens stands at the tube. This one is the comparison with a
first lens of acrylic. The table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 12. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | magnification | F-number | half field (deg) | d12 | object distance |
|---|---|---|---|---|---|---|
| 1 | 66.3087 | -0.1267 | 1.003 | 41.8 | 23.622 | 588.5231 |
| 2 | 66.6723 | -0.1128 | 1.006 | 41.8 | 23.104 | 656.4414 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.19 | 8 | 1.49354 / 57.3 | asphere |
| 2 | 116.7615 | 9.89379 | air | asphere |
| 3 | -163.1777 | 6 | 1.49354 / 57.3 | asphere |
| 4 | -136.3949 | -1 | air | asphere |
| 5 | infinity | 2 | air |  |
| 6 | 69 | 23 | 1.64129 / 55.2 |  |
| 7 | -119.5329 | 1 | air |  |
| 8 | -275.9568 | 6 | 1.49354 / 57.3 | asphere |
| 9 | -534.2955 | 2.23492 | air | asphere |
| 10 | infinity | 4.47761 | air |  |
| 11 | -201.2641 | 7 | 1.49354 / 57.3 | asphere |
| 12 | -78.7904 | d12 | air | asphere |
| 13 | -38.1463 | 4 | 1.49354 / 57.3 | asphere |
| 14 | -38.5 | 9 | 1.43300 / 50.0 | cooling liquid |
| 15 | infinity | 13.1 | 1.56600 / 50.0 | glass of the tube |
| 16 | -350 | 0.00117 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.0109E-06 | -8.2597E-10 | 1.217E-13 | 7.555E-17 | 8.7298E-21 | -5.9445E-24 |
| 2 | 0 | -2.9455E-07 | 6.9903E-10 | -3.0506E-13 | 1.0098E-15 | -7.8244E-19 | 2.1627E-22 |
| 3 | 0 | 1.4267E-06 | 2.1508E-10 | -7.5383E-14 | -5.8333E-17 | -3.8431E-21 | 9.0962E-24 |
| 4 | 0 | 1.0641E-06 | -4.2445E-10 | 2.6191E-13 | -3.2967E-19 | -2.5491E-20 | 2.1725E-23 |
| 8 | 0 | 2.4624E-06 | 1.4061E-09 | -8.5342E-13 | 2.0272E-16 | 4.4745E-19 | -1.7132E-22 |
| 9 | 0 | 2.1202E-06 | 2.3803E-10 | 3.2076E-13 | -5.5872E-16 | -5.6202E-19 | 5.4357E-22 |
| 11 | 0 | -1.29E-06 | -3.3311E-09 | 1.0466E-11 | -1.5627E-14 | 1.1768E-17 | -3.1093E-21 |
| 12 | 0 | -3.0486E-07 | 1.8599E-09 | -4.275E-12 | 9.7213E-15 | -8.4482E-18 | 3.7316E-21 |
| 13 | 0 | -7.9712E-06 | 2.0006E-08 | -4.0203E-11 | 3.7811E-14 | -1.3403E-17 | -1.2379E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 66.3087 | mm | 0.1326174 | printed | Table 5 |
| magnification_1 | magnification | position 1 | -0.1267 |  | 0.000507 | printed | Table 5 |
| f_2 | focal length | position 2 | 66.6723 | mm | 0.1333446 | printed | Table 5 |
| magnification_2 | magnification | position 2 | -0.1128 |  | 0.000451 | printed | Table 5 |
| bf_2 | paraxial image from the last surface of the table | position 2 | 0.00117 | mm | 0.16 | printed | Table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- F-number: the patent prints the working F-number for the close screen, 1.13 and 1.12. Here it is
  divided by 1 + magnification, which gives the F-number for a far object.
- Object distance: not printed. It follows from the printed magnification.
- The last distance of the table is the best place for the picture, a little off the paraxial focus.
  So the paraxial image distance is compared only where both are close, with a tolerance for that.
- The table was read by an AI from the text of the patent and traced before it was taken.
