# Endoscope objective, 2 gradient lenses

- lens: US5377047A/table-1
- source: US5377047A
- example: Table 1
- type: endoscope objective
- elements: 2
- surfaces: sphere
- materials: gradient index
- configurations: 1
- object: finite
- magnification: -0.339
- wavelength_um: 0.5876
- reading: AI

## Description

The front part of a cheap endoscope that is thrown away after use. Two lenses of gradient glass, the
first with an index that rises toward the edge and the second with one that falls, correct the color
as well as many ordinary lenses would.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r², where r is the distance from the axis in mm. It does not change along
  the axis.

## System

- Object at a distance of 2 from surface 1.
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5 | gradient 1 | NEGRIN, gradient glass |
| 2 | 1.24839 | 2.224813 | air |  |
| 3 | infinity | 1.387962 | air | stop |
| 4 | 11.48559 | 2.781881 | gradient 2 | POGRIN, gradient glass |
| 5 | -7.30623 | 3.210405 | air |  |

Both materials are gradient glass (the table below).

| gradient | wavelength (um) | N0 | N1 |
|---|---|---|---|
| 1 | 0.656 | 1.50473 | 6.934E-02 |
| 1 | 0.588 | 1.50741 | 6.790E-02 |
| 1 | 0.486 | 1.514 | 6.456E-02 |
| 2 | 0.656 | 1.6613 | -6.369E-02 |
| 2 | 0.588 | 1.6672 | -6.350E-02 |
| 2 | 0.486 | 1.6821 | -6.298E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | distance from the last surface to the image | 588 nm | 3.210405 | mm | 0.004 | printed | table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Image distance: traced near the axis through the gradients with the printed numbers. It comes out
  at 3.2102 mm at 588 and 656 nm and at 3.2129 mm at 486 nm (printed 3.210405), so the table is
  right and the color is well corrected. The focal length is 1.149 mm and the magnification -0.339;
  the patent prints neither.
- Stop: the row "STO" of the table. The text calls it a field stop.
- The text prints the image distance as "3,210 mm" with a comma.
- The table was read by an AI from the text of the patent and traced before it was taken.
