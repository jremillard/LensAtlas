# Lens for inspection cameras, 35 mm f/2, example 4

- lens: US11009688B2/example-4
- source: US11009688B2
- example: Numerical Example 4, Tables 4A to 4C, in text.md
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
| 1 | 41.437 | 4.5 | 1.59522 / 67.73 | S-FPM2 |
| 2 | -74.27 | 0.3 | air |  |
| 3 | 14.109 | 2.38 | 1.85150 / 40.78 | S-LAH89 |
| 4 | 24.543 | 0.93 | air |  |
| 5 | 20.318 | 1.2 | 1.57501 / 41.50 | S-TIL27 |
| 6 | 9.032 | 3.36 | air |  |
| 7 | infinity | 3.14 | air | aperture stop |
| 8 | -14.368 | 4.5 | 1.71736 / 29.52 | S-TIH1 |
| 9 | 19.85 | 5.81 | 1.71300 / 53.87 | S-LAL8 |
| 10 | -19.332 | 0.3 | air |  |
| 11 | 30.332 | 2.19 | 1.83481 / 42.72 | S-LAH55V |
| 12 | -140.123 | 2 | air |  |
| 13 | 55.096 | 1.2 | 1.71736 / 29.52 | S-TIH1 |
| 14 | 10.299 | 3.81 | air |  |
| 15 | -11.409 | 3.22 | 1.56384 / 60.67 | S-BAL41 |
| 16 | -19.411 | 0.3 | air |  |
| 17 | 28.933 | 3.86 | 1.85150 / 40.78 | S-LAH89 |
| 18 | -29.19 | 11.89 | air |  |
| 19 | infinity | 0.75 | 1.51633 / 64.14 | filter |
| 20 | infinity | 1.004313 | air |  |

Materials are index / Abbe number; the glass names of Ohara stand in the notes column.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35 | mm | 0.02 | printed | data of Example 4 |
| f1 | focal length of the first lens group (surfaces 1 to 12), f1/f times 35 |  | 26.25 | mm | 0.2 | printed | Table 4C |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is for an object at infinity. For a magnification of -0.2 the thickness of surface 12 is
  5.89798, for -0.4 it is 9.79596; the first group moves, the second one stands still.
- The distance behind the filter is not printed; it is calculated.
- The table prints the used diameters of the surfaces: 1: 17.5, 2: 17.1, 3: 15.8, 4: 14.9, 5: 14, 6:
  12.2, 7: 11.8, 8: 11.1, 9: 12.1, 10: 12.6, 11: 13.1, 12: 13, 13: 12, 14: 11.3, 15: 11.6, 16: 14.2,
  17: 16.2, 18: 16.3, 19: 64.14.
- The table was read by an AI from the text of the patent and traced before it was taken.
