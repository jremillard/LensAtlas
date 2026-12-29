# Projection lens for a television tube, 138 mm

- lens: USRE35310E/table-iv
- source: USRE35310E
- example: Table IV, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: see the table
- magnification: see the table
- wavelength_um: 0.54607
- reading: AI

## Description

A lens for projection television, by U.S. Precision Lens, from the patent "Color corrected
projection lens". It throws the picture of a bright one-color tube on a large screen. A weak front
lens with aspheres corrects the errors of the wide beam, the lenses in the middle do the work, and a
strong negative lens stands at the tube. It can be focused for screens at many distances. The table
runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 10. No expected value depends on it.
- Aperture: not given.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | magnification | Z1 | Z2 | object distance |
|---|---|---|---|---|---|
| 1 | 138 | -0.076 | 26.25 | 28.88 | 2023.055 |
| 2 | 140.4 | -0.044 | 29.1 | 22.56 | 3397.953 |
| 3 | 142.3 | -0.021 | 31.37 | 17.93 | 6980.835 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.9194 | 33.5 | 1.49354 / 57.34 |  |
| 2 | 658.9023 | 3.5151 | air | asphere |
| 3 | -548.1886 | 9 | 1.59495 / 30.70 | asphere |
| 4 | 287.3305 | Z1 | air | asphere |
| 5 | 93.2579 | 31 | 1.64128 / 55.19 |  |
| 6 | -267.6059 | 0.2 | air |  |
| 7 | 418.1418 | 8 | 1.59495 / 30.70 | asphere |
| 8 | 93.2263 | Z2 | air | asphere |
| 9 | 158.239 | 18 | 1.49354 / 57.34 | asphere |
| 10 | -1011.309 | 40.8304 | air | asphere |
| 11 | -59.1138 | 5 | 1.49354 / 57.34 | asphere |
| 12 | -66.5 | 7 | 1.43900 / 55.00 | cooling liquid |
| 13 | infinity | 10.3 | 1.53700 / 50.00 | glass of the tube |
| 14 | infinity | -0.0004 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -2.3232E-07 | 4.2953E-12 | 2.2237E-15 | 2.8556E-18 | -1.0121E-21 | 5.5278E-26 |
| 3 | 0 | 2.9504E-08 | 8.5467E-12 | 5.263E-16 | -5.1414E-19 | -1.1801E-22 | -2.8899E-27 |
| 4 | 0 | 4.3027E-07 | 2.9611E-11 | 2.8426E-15 | -2.7848E-18 | 3.3655E-22 | 2.4211E-26 |
| 7 | 0 | -1.6002E-07 | 9.2877E-11 | -3.6095E-14 | 5.5299E-18 | -4.0886E-22 | -4.9637E-26 |
| 8 | 0 | 1.2375E-07 | 1.7993E-10 | -4.368E-14 | 7.2048E-18 | 3.8525E-21 | -9.0356E-25 |
| 9 | 0 | 2.1084E-07 | -5.0871E-11 | 2.6661E-14 | -8.8729E-18 | 1.0243E-21 | 1.6196E-26 |
| 10 | 0 | 6.6547E-08 | 7.6684E-13 | -3.3818E-14 | 3.4535E-18 | 9.2518E-22 | -3.0429E-25 |
| 11 | 0 | -2.0945E-07 | -1.0691E-10 | 1.6506E-13 | 8.3919E-19 | -2.3434E-20 | 5.7245E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 138 | mm | 0.276 | printed | Table IV, Table VIII |
| magnification_1 | magnification | position 1 | -0.076 |  | 0.000304 | printed | Table IV, Table VIII |
| f_2 | focal length | position 2 | 140.4 | mm | 0.2808 | printed | Table IV, Table VIII |
| magnification_2 | magnification | position 2 | -0.044 |  | 0.000176 | printed | Table IV, Table VIII |
| f_3 | focal length | position 3 | 142.3 | mm | 0.2846 | printed | Table IV, Table VIII |
| magnification_3 | magnification | position 3 | -0.021 |  | 8.4e-05 | printed | Table IV, Table VIII |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table names the radius of flat surfaces plano.
- Object distance: not printed. It follows from the printed magnification.
- The last distance of the table is the best place for the picture, a little off the paraxial focus.
  So the paraxial image distance is compared only where both are close, with a tolerance for that.
- The table was read by an AI from the text of the patent and traced before it was taken.
