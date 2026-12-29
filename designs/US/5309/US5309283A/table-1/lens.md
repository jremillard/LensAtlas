# Projection lens for a television tube, 117.8 mm, F/1.2

- lens: US5309283A/table-1
- source: US5309283A
- example: Table 1, in text.md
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

| position | focal length | magnification | F-number | d4 | d15 | object distance |
|---|---|---|---|---|---|---|
| 1 | 117.77 | -0.056 | 1.222 | 3.445 | 44.246 | 2254.394 |
| 2 | 119.109 | -0.042 | 1.219 | 3.696 | 42.918 | 2988.263 |
| 3 | 120.449 | -0.028 | 1.216 | 3.986 | 41.624 | 4455.025 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 144.6311 | 12 | F2 |  |
| 2 | 215.9846 | 14.48 | air |  |
| 3 | -19606.4994 | 8.95 | ACRYLIC | asphere |
| 4 | -4146.6201 | d4 | air | asphere |
| 5 | 83.9872 | 9.5 | ACRYLIC | asphere |
| 6 | 81.769 | 9.54 | air | asphere |
| 7 | -278.1134 | 5.81 | FD10 |  |
| 8 | 107.8228 | 0.04 | air |  |
| 9 | 108.1114 | 24.02 | BACD18 |  |
| 10 | -175.6724 | 0.2 | air |  |
| 11 | 99.2294 | 22.43 | BACD5 |  |
| 12 | -262.3674 | 5.7 | air |  |
| 13 | infinity | 25.0106 | air |  |
| 14 | 200.0083 | 9 | ACRYLIC | asphere |
| 15 | 166.2227 | d15 | air | asphere |
| 16 | -56.8907 | 4 | ACRYLIC | asphere |
| 17 | -65 | 8.7 | 1.439 / 55 | cooling liquid |
| 18 | infinity | 6.5 | 1.539 / 59 | glass of the tube |
| 19 | infinity | -0.01164 | air |  |

Index at 546.1 nm: F2 1.62409, ACRYLIC 1.49354, FD10 1.73432, BACD18 1.64129, BACD5 1.59142. The
others are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | -9.5782E-07 | -2.6543E-10 | 1.144E-13 | -2.5396E-17 | 4.1825E-21 | -8.7871E-25 |
| 4 | 0 | -1.4291E-06 | 1.7731E-11 | 1.2522E-14 | 4.6265E-18 | -3.7253E-21 | 2.9931E-25 |
| 5 | 0 | -1.8281E-06 | -1.6585E-10 | -1.738E-14 | -1.3368E-17 | 9.8454E-21 | -9.5039E-25 |
| 6 | 0 | -1.3793E-06 | -4.3154E-10 | 9.9776E-14 | -3.0724E-17 | 1.5142E-20 | -2.3041E-24 |
| 14 | 0 | 5.2256E-07 | -4.6735E-10 | -2.3299E-14 | 3.0608E-17 | 1.9759E-21 | -4.1345E-24 |
| 15 | 0 | 1.1857E-06 | -5.3358E-10 | 1.485E-13 | -7.6509E-17 | 4.1679E-20 | -8.7734E-24 |
| 16 | 0 | -1.5543E-06 | 2.4641E-09 | -1.4266E-12 | 3.3578E-16 | 6.7132E-21 | -8.1106E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 117.77 | mm | 0.23554 | printed | Table 1 |
| magnification_1 | magnification | position 1 | -0.056 |  | 0.000224 | printed | Table 1 |
| bf_1 | paraxial image from the last surface of the table | position 1 | -0.01164 | mm | 0.19 | printed | Table 1 |
| f_2 | focal length | position 2 | 119.109 | mm | 0.238218 | printed | Table 1 |
| magnification_2 | magnification | position 2 | -0.042 |  | 0.000168 | printed | Table 1 |
| bf_2 | paraxial image from the last surface of the table | position 2 | -0.01164 | mm | 0.05 | printed | Table 1 |
| f_3 | focal length | position 3 | 120.449 | mm | 0.240898 | printed | Table 1 |
| magnification_3 | magnification | position 3 | -0.028 |  | 0.000112 | printed | Table 1 |
| bf_3 | paraxial image from the last surface of the table | position 3 | -0.01164 | mm | 0.15 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names the materials and prints no index. ACRYLIC, STYRENE and POLYCARB have the index
  that the same company prints in other patents, the glasses that of the makers' data.
- F-number: the patent prints the working F-number for the close screen, 1.29 and 1.27 and 1.25.
  Here it is divided by 1 + magnification, which gives the F-number for a far object.
- Object distance: not printed. It follows from the printed magnification.
- The last distance of the table is the best place for the picture, a little off the paraxial focus.
  So the paraxial image distance is compared only where both are close, with a tolerance for that.
- The table was read by an AI from the text of the patent and traced before it was taken.
