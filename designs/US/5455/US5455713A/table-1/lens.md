# Projection lens for a television tube, 130.4 mm, F/1.2

- lens: US5455713A/table-1
- source: US5455713A
- example: Table 1, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 130.379
- f_number: 1.2
- half_field_deg: 33.7
- magnification: -0.0288
- wavelength_um: 0.54607
- reading: AI

## Description

A lens for projection television, by U.S. Precision Lens, from the patent "High performance,
thermally-stabilized projection television lens systems". It throws the picture of a bright
one-color tube on a large screen. A weak front lens with aspheres corrects the errors of the wide
beam, the lenses in the middle do the work, and a strong negative lens stands at the tube. Most of
the power is in glass, so warmth hardly moves the focus. The table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 4701.863 from surface 1.
- Stop: not given in the text. Use surface 12. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -121.7737 | 8.37 | 1.49354 / 57.3 | asphere |
| 2 | -1029.327 | 3.34 | air | asphere |
| 3 | 141.6387 | 23.37 | 1.66152 / 50.6 |  |
| 4 | -382.5782 | 19.19539 | air |  |
| 5 | -4688.8472 | 6.27 | 1.76859 / 26.3 |  |
| 6 | 114.4127 | 0.06 | air |  |
| 7 | 114.7817 | 21.33 | 1.61521 / 58.3 |  |
| 8 | -1160.696 | 0.15 | air |  |
| 9 | 105.238 | 27.8 | 1.51872 / 64.0 |  |
| 10 | -233.0829 | 14.05866 | air |  |
| 11 | -272.303 | 10 | 1.49354 / 57.3 | asphere |
| 12 | -245.4825 | 63.06959 | air | asphere |
| 13 | -59.1165 | 5 | 1.49354 / 57.3 | asphere |
| 14 | -66 | 13 | 1.44300 / 50.0 | cooling liquid |
| 15 | infinity | 7 | 1.53700 / 50.0 | glass of the tube |
| 16 | infinity | -0.00461 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 6.2371E-07 | -1.5969E-10 | 3.9741E-14 | -5.9196E-18 | 3.7647E-22 | 4.0733E-28 |
| 2 | 0 | 7.7608E-07 | -1.427E-10 | 3.9892E-14 | -5.5063E-18 | 1.2298E-22 | 4.3088E-26 |
| 11 | 0 | 4.3194E-07 | -2.7826E-11 | 1.6666E-14 | -1.5625E-17 | 3.4447E-21 | -5.1785E-25 |
| 12 | 0 | 6.1134E-07 | 7.3788E-11 | -7.0154E-14 | 3.0483E-17 | -9.7051E-21 | 8.0774E-25 |
| 13 | 0 | -4.6426E-07 | 4.2269E-10 | -1.8385E-13 | 3.4991E-17 | 2.7468E-21 | -1.4407E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 130.379 | mm | 0.260758 | printed | Table 1 |
| magnification | magnification |  | -0.0288 |  | 0.000115 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: not printed. It follows from the printed magnification.
- The last distance of the table is the best place for the picture, a little off the paraxial focus.
  So the paraxial image distance is compared only where both are close, with a tolerance for that.
- The table was read by an AI from the text of the patent and traced before it was taken.
