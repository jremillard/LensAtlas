# Lens for inspection cameras, 35 mm f/2, example 1

- lens: US11009688B2/example-1
- source: US11009688B2
- example: Numerical Example 1, Tables 1A to 1C, in text.md
- type: inspection lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35.0
- f_number: 2.0
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Ricoh for machines that check goods on a production line, from the patent "Image
forming lens, imaging apparatus, inspection apparatus". The front group moves for objects near by,
down to 0.4 times their size.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 5.5.
- Image plane: the paraxial focus. The last thickness is calculated.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.496 | 4.14 | 1.60300 / 65.44 | S-PHM53 |
| 2 | -84.046 | 0.3 | air |  |
| 3 | 13.842 | 2.03 | 1.85026 / 32.27 | S-LAH71 |
| 4 | 18.344 | 1.12 | air |  |
| 5 | 17.83 | 1.2 | 1.62588 / 35.70 | S-TIM1 |
| 6 | 9.35 | 3.47 | air |  |
| 7 | infinity | 3.03 | air | aperture stop |
| 8 | -13.124 | 4.5 | 1.69895 / 30.13 | S-TIM35 |
| 9 | 20.191 | 6.17 | 1.71300 / 53.87 | S-LAL8 |
| 10 | -18.997 | 0.3 | air |  |
| 11 | 39.694 | 2.21 | 1.83481 / 42.72 | S-LAL55V |
| 12 | -89.77 | 2 | air |  |
| 13 | 108.598 | 1.2 | 1.68893 / 31.07 | S-TIM28 |
| 14 | 12.702 | 4.07 | air |  |
| 15 | -11.676 | 1.2 | 1.51633 / 64.14 | S-BSL7 |
| 16 | -18.599 | 0.3 | air |  |
| 17 | 36.934 | 3.49 | 1.85150 / 40.78 | S-LAH89 |
| 18 | -26.901 | 15.33 | air |  |
| 19 | infinity | 0.75 | 1.51633 / 64.14 | filter |
| 20 | infinity | 1.004191 | air |  |

Materials are index / Abbe number; the glass names of Ohara stand in the notes column.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35 | mm | 0.02 | printed | data of Example 1 |
| f1 | focal length of the first lens group (surfaces 1 to 12), f1/f times 35 |  | 28.35 | mm | 0.2 | printed | Table 1C |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Abbe number of surface 9: the patent prints 58.87, used is 53.87, the one of the named glass S-LAL8.
  The other three examples print 53.87 for it.
- The table is for an object at infinity. For a magnification of -0.2 the thickness of surface 12 is
  6.64354, for -0.4 it is 11.2871; the first group moves, the second one stands still.
- The distance behind the filter is not printed; it is calculated.
- The table prints the used diameters of the surfaces: 1: 17.5, 2: 17, 3: 15.6, 4: 14.6, 5: 13.8, 6:
  12.1, 7: 11.6, 8: 10.9, 9: 12, 10: 12.6, 11: 13.1, 12: 13.1, 13: 12.4, 14: 12, 15: 12.3, 16: 13.6,
  17: 15.2, 18: 15.4, 19: 64.14.
- The table was read by an AI from the text of the patent and traced before it was taken.
