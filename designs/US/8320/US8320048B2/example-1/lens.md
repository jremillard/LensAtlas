# Projection lens, 6 elements, 1 mm

- lens: US8320048B2/example-1
- source: US8320048B2
- example: Example 1, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujifilm from the patent "Projection lens and projection-type display apparatus
using the lens". It has 6 elements with 4 aspheric surfaces. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 111.85 from surface 1.
- Stop: surface 5.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.865 | 1.05 | 1.491 / 57.6 | asphere |
| 2 | -6.094 | 1.8 | air | asphere |
| 3 | 56.155 | 0.4 | 1.804 / 46.6 |  |
| 4 | 2.366 | 5.7 | air |  |
| 5 | infinity | 0.62 | air | mask, stop |
| 6 | 5.826 | 2.07 | 1.6318 / 23.2 | asphere |
| 7 | 7.899 | 1.74 | air | asphere |
| 8 | 17.845 | 1.38 | 1.5174 / 52.4 |  |
| 9 | -2.851 | 0.1 | air |  |
| 10 | 8.993 | 0.29 | 1.8467 / 23.8 |  |
| 11 | 2.601 | 1.73 | 1.4875 / 70.2 |  |
| 12 | -4.62 | 4.22 | air |  |
| 13 | infinity | 0.31 | 1.4875 / 70.2 | plane plate |
| 14 | infinity | -0.001156332 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1 | 6.19881E-02 | -7.85767E-03 | 1.31173E-03 | -1.9867E-04 | 4.81179E-06 | -3.54502E-06 | 2.35813E-06 | -4.24493E-07 | 3.30411E-08 | -9.7584E-10 |
| 2 | -1 | 2.34938E-02 | 1.20264E-02 | -2.19444E-03 | -1.41495E-04 | 1.06233E-05 | 1.92512E-06 | 8.93649E-07 | -1.93273E-07 | 1.41346E-08 | -3.91085E-10 |
| 6 | 0 | 0 | 3.19509E-03 | 0 | 1.7528E-02 | 0 | -1.22542E-02 | 0 | 3.02798E-03 | 0 | 0 |
| 7 | 0 | 0 | 3.27452E-02 | 0 | 2.64792E-03 | 0 | 3.54601E-03 | 0 | -6.94095E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length is 1.
- The text gives the F-number and the half field for three examples together: F/2.00 to F/2.40 and
  55.5 to 55.8 degrees.
- Lengths have two decimals only at a focal length of 1, so the image is calculated less sharp than
  it was designed.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
