# Projection lens for a television tube, 99 mm, F/1.1

- lens: USRE35310E/table-i
- source: USRE35310E
- example: Table I, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 99.0
- f_number: 1.1
- wavelength_um: 0.54607
- reading: AI

## Description

A lens for projection television, by U.S. Precision Lens, from the patent "Color corrected
projection lens". It throws the picture of a bright one-color tube on a large screen. A weak front
lens with aspheres corrects the errors of the wide beam, the lenses in the middle do the work, and a
strong negative lens stands at the tube. A strong and a weak kind of plastic correct the colors. The
table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1353.167 from surface 1.
- Stop: not given in the text. Use surface 8. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.7613 | 20 | 1.49354 / 57.34 | asphere |
| 2 | -669.9136 | 4.6902 | air | asphere |
| 3 | -116.8472 | 7 | 1.59495 / 30.70 |  |
| 4 | 1056.402 | 23.6442 | air | asphere |
| 5 | 70.9138 | 28 | 1.64128 / 55.19 |  |
| 6 | -124.5127 | 0.5 | air |  |
| 7 | -105.1656 | 8.23 | 1.59495 / 30.70 | asphere |
| 8 | -269.9804 | 55.3717 | air | asphere |
| 9 | -59.4288 | 3.75 | 1.49354 / 57.34 | asphere |
| 10 | -58 | 8 | 1.42900 / 50.00 | cooling liquid |
| 11 | infinity | 5.75 | 1.53700 / 50.00 | glass of the tube |
| 12 | infinity | -0.0002 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 1.3258 | -4.2555E-07 | -4.9543E-10 | 2.648E-13 | -2.0345E-16 | 6.1635E-20 | -1.2486E-23 |
| 2 | 1.3258 | -5.2887E-07 | -2.3095E-10 | 6.0365E-14 | 6.6225E-17 | -5.4544E-20 | 1.1586E-23 |
| 4 | 1.3258 | -2.2688E-08 | 1.8679E-11 | -5.2303E-14 | -2.0711E-17 | 9.08E-21 | -1.5468E-24 |
| 7 | 1.3258 | -2.0618E-07 | 7.8774E-10 | -4.2344E-13 | 1.1201E-16 | -2.4723E-20 | 3.9342E-24 |
| 8 | 1.3258 | 7.7243E-07 | 6.852E-10 | -2.1054E-14 | -1.5621E-16 | 5.4388E-20 | -7.0704E-24 |
| 9 | 1.3258 | -1.9224E-06 | 1.0054E-10 | -5.1595E-14 | 7.0329E-17 | 5.1214E-20 | -4.2912E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 99 | mm | 1 | printed | Table I, Table VIII |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table names the radius of flat surfaces plano.
- The last distance of the table is the best place for the picture, a little off the paraxial focus.
  So the paraxial image distance is compared only where both are close, with a tolerance for that.
- Object distance: not printed, and no magnification either. It is chosen so that the paraxial image
  lies at the printed end of the table.
- The conic constant 1.3258 is printed once for all aspheres of Tables I to III.
- The table was read by an AI from the text of the patent and traced before it was taken.
