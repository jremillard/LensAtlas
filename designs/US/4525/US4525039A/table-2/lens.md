# Camera lens, 7 elements, 11.27 mm, f/3.86

- lens: US4525039A/table-2
- source: US4525039A
- example: TABLES IIa and IIb in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.27
- f_number: 3.86
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by ? from the patent "Objective lens". It has 7 elements with spherical surfaces only.
The focal length is 11.27 mm at f/3.86.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.4 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.15 | 1.45 | element 1 |
| 2 | -10.43 | 1.86 | air |  |
| 3 | -4.45 | 0.77 | 1.8 | element 2 |
| 4 | 11.72 | 5.65 | 1.49 | element 3 |
| 5 | -8.01 | 0.19 | air |  |
| 6 | -18.371 | 4.62 | 1.62 | element 4 |
| 7 | -14.531 | 0.19 | air |  |
| 8 | 57.371 | 6.92 | 1.62 | element 5 |
| 9 | -18.7 | 0.19 | air |  |
| 10 | 36.623 | 1.54 | 1.72 | element 6 |
| 11 | 10.11 | 11 | 1.62 | element 7 |
| 12 | -57.652 | 14.56 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.27 | mm | 0.12 | printed | TABLES IIa and IIb in text.md |
| bf | paraxial focus from the last surface |  | 14.56 | mm | 0.12 | printed | TABLES IIa and IIb in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indexes are printed with two decimals only. The printed focal length and image distance agree
  within 1 %.
- Table IIa prints surface 8 as 57.652 and surface 12 as -17.652, Table IIb as 57.371 and -57.652.
  The radii of Table IIb are used: with -17.652 the focal length would be 8.4.
- A second diaphragm of 2.80 diameter stands 0.87 behind surface 2 against stray light. The iris in
  front has a diameter of 2.92.
- The front surface is plane, so that the lens can be used in air and under water.
- The table was read by an AI from the text of the patent and traced before it was taken.
