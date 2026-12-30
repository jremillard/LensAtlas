# Lens for inspection cameras, 35 mm f/2, example 3

- lens: US11009688B2/example-3
- source: US11009688B2
- example: Numerical Example 3, Tables 3A to 3C, in text.md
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
| 1 | 53.872 | 4.5 | 1.59522 / 67.73 | S-FPM2 |
| 2 | -68.277 | 0.3 | air |  |
| 3 | 14.752 | 2.38 | 1.78590 / 44.20 | S-LAH51 |
| 4 | 26.491 | 0.68 | air |  |
| 5 | 18.377 | 1.2 | 1.51823 / 58.90 | S-NSL3 |
| 6 | 9.327 | 3.51 | air |  |
| 7 | infinity | 3.17 | air | aperture stop |
| 8 | -14.743 | 4.5 | 1.71736 / 29.52 | S-TIH1 |
| 9 | 19.133 | 5.07 | 1.71300 / 53.87 | S-LAL8 |
| 10 | -19.192 | 0.3 | air |  |
| 11 | 31.669 | 2.16 | 1.83481 / 42.72 | S-LAH55V |
| 12 | -120.942 | 2 | air |  |
| 13 | 63.546 | 1.2 | 1.80000 / 29.84 | S-NBH55 |
| 14 | 10.839 | 3.85 | air |  |
| 15 | -10.338 | 3.51 | 1.71300 / 53.87 | S-LAL8 |
| 16 | -15.015 | 0.3 | air |  |
| 17 | 31.719 | 3.89 | 1.83481 / 42.72 | S-LAH55V |
| 18 | -29.302 | 14.33 | air |  |
| 19 | infinity | 0.75 | 1.51633 / 64.14 | filter |
| 20 | infinity | 0.9968715 | air |  |

Materials are index / Abbe number; the glass names of Ohara stand in the notes column.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35 | mm | 0.02 | printed | data of Example 3 |
| f1 | focal length of the first lens group (surfaces 1 to 12), f1/f times 35 |  | 25.2 | mm | 0.2 | printed | Table 3C |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is for an object at infinity. For a magnification of -0.2 the thickness of surface 12 is
  5.60117, for -0.4 it is 9.20234; the first group moves, the second one stands still.
- The distance behind the filter is not printed; it is calculated.
- The table prints the used diameters of the surfaces: 1: 17.5, 2: 17.2, 3: 16.1, 4: 15.3, 5: 14.4,
  6: 12.6, 7: 12.1, 8: 11.2, 9: 12, 10: 12.4, 11: 12.9, 12: 12.8, 13: 11.8, 14: 11.2, 15: 11.5, 16:
  14.4, 17: 16.8, 18: 16.8, 19: 64.14.
- The table was read by an AI from the text of the patent and traced before it was taken.
