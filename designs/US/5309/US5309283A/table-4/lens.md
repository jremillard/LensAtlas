# Projection lens for a television tube, 115.1 mm, F/1.2

- lens: US5309283A/table-4
- source: US5309283A
- example: Table 4, in text.md
- type: projection lens
- elements: 10
- surfaces: sphere, even asphere
- materials: glass names
- configurations: 3
- object: finite
- focal_length_mm: see the table
- f_number: see the table
- magnification: see the table
- wavelength_um: 0.54607
- reading: AI

## Description

A lens for projection television, by U.S. Precision Lens, from the patent "Hybrid, color-corrected,
projection TV lens system". It throws the picture of a bright one-color tube on a large screen. A
weak front lens with aspheres corrects the errors of the wide beam, the lenses in the middle do the
work, and a strong negative lens stands at the tube. Plastic lenses with aspheres and glass lenses
share the work, and a pair of glasses corrects the colors. The table runs from the screen to the
tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are given by name. The index is that at the e line (546.1 nm), see below the table.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 15. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | magnification | F-number | d7 | d15 | object distance |
|---|---|---|---|---|---|---|
| 1 | 115.084 | -0.104 | 1.187 | 1.233 | 71.992 | 1263.076 |
| 2 | 116.343 | -0.0889 | 1.185 | 1.04 | 70.624 | 1466.42 |
| 3 | 117.042 | -0.081 | 1.184 | 1 | 69.89 | 1603.339 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | air |  |
| 2 | 120.835 | 13.68 | FD2 |  |
| 3 | 326.1831 | 9.97889 | air |  |
| 4 | -179.0119 | 8.95 | ACRYLIC | asphere |
| 5 | -1531.4489 | 5.98212 | air | asphere |
| 6 | 403.3625 | 10.89 | ACRYLIC | asphere |
| 7 | -536.1054 | d7 | air | asphere |
| 8 | -170.4515 | 5.81 | FD11 |  |
| 9 | 161.1661 | 0.0581 | air |  |
| 10 | 162.1419 | 27.19775 | BACD18 |  |
| 11 | -156.1028 | 0.29051 | air |  |
| 12 | 91.6812 | 27.58 | BACD5 |  |
| 13 | -276.598 | 7.26911 | air |  |
| 14 | -576.2726 | 10.89 | ACRYLIC | asphere |
| 15 | 1976.2529 | d15 | air | asphere |
| 16 | -55.5302 | 4 | ACRYLIC | asphere |
| 17 | -64 | 8.7 | 1.439 / 55 | cooling liquid |
| 18 | infinity | 6.5 | 1.539 / 59 | glass of the tube |
| 19 | infinity | 0.00501 | air |  |

Index at 546.1 nm: FD2 1.65222, ACRYLIC 1.49354, FD11 1.79192, BACD18 1.64129, BACD5 1.59142. The
others are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 4 | 0 | 2.122E-07 | -4.3823E-11 | 2.2121E-14 | -2.0615E-18 | 4.2281E-22 | -4.0955E-25 |
| 5 | 0 | -6.181E-07 | 6.9851E-11 | -2.8868E-14 | 1.8352E-19 | 1.8032E-21 | -1.808E-24 |
| 6 | 0 | -2.197E-06 | -3.6701E-10 | 2.0169E-14 | 2.6033E-17 | 2.7029E-20 | -7.9247E-24 |
| 7 | 0 | -1.2539E-06 | -4.9393E-10 | 2.3141E-13 | -2.6285E-17 | 1.2458E-20 | -1.8207E-24 |
| 14 | 0 | 1.0202E-06 | -5.9695E-11 | 3.8512E-14 | -2.0203E-17 | 2.4522E-21 | -1.6502E-25 |
| 15 | 0 | 1.5664E-06 | 1.2304E-10 | -6.8053E-14 | 6.2021E-17 | -1.5021E-20 | 1.4658E-24 |
| 16 | 0 | -6.7977E-07 | 8.2191E-10 | -4.8179E-13 | 2.9742E-16 | -1.0788E-19 | 1.8002E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 115.084 | mm | 0.230168 | printed | Table 4 |
| magnification_1 | magnification | position 1 | -0.104 |  | 0.000416 | printed | Table 4 |
| f_2 | focal length | position 2 | 116.343 | mm | 0.232686 | printed | Table 4 |
| magnification_2 | magnification | position 2 | -0.0889 |  | 0.000356 | printed | Table 4 |
| f_3 | focal length | position 3 | 117.042 | mm | 0.234084 | printed | Table 4 |
| magnification_3 | magnification | position 3 | -0.081 |  | 0.000324 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names the materials and prints no index. ACRYLIC, STYRENE and POLYCARB have the index
  that the same company prints in other patents, the glasses that of the makers' data.
- F-number: the patent prints the working F-number for the close screen, 1.31 and 1.29 and 1.28.
  Here it is divided by 1 + magnification, which gives the F-number for a far object.
- Object distance: not printed. It follows from the printed magnification.
- The last distance of the table is the best place for the picture, a little off the paraxial focus.
  So the paraxial image distance is compared only where both are close, with a tolerance for that.
- The table was read by an AI from the text of the patent and traced before it was taken.
