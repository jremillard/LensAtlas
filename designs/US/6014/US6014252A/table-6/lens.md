# Four-mirror projection system for extreme ultraviolet light, NA 0.1, 1/4x, stop at mirror M3

- lens: US6014252A/table-6
- source: US6014252A
- example: Tables 6 and 7 (FIG. 4), in text.md
- type: lithography, mirrors
- elements: 4
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.1
- object_field_mm: 211
- wavelength_um: 0.0134
- reading: AI

## Description

Projection system for chip making at 13.4 nm, from the American program for extreme ultraviolet
lithography. The light falls on all four mirrors at small angles, so that simple coatings of even
thickness will do. The third mirror is the aperture stop.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The wavelength is 13.4 nm. There is no glass.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1217.6324 from surface 1.
- Stop: surface 3.
- Numerical aperture at the object 0.025.
- Fields, object height in mm, in y: 208, 211, 214. They lie in a ring around the axis.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 7209.8 | -687.87712 | mirror | mirror M1 |
| 2 | even asphere | 1254 | 511.9303 | mirror | mirror M2 |
| 3 | sphere | 396.47273 | -266.70187 | mirror | mirror M3 |
| 4 | even asphere | 536.32695 | 493.652606 | mirror | mirror M4 |
| 5 | sphere | infinity |  |  | image |

All surfaces are mirrors.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -5.8979E-11 | -7.6601E-16 | 2.2465E-20 | -3.0192E-25 |
| 2 | -1.157332 | 0 | -1.3838E-16 | 2.6899E-21 | -5.5472E-26 |
| 4 | 0.116 | 0 | 2.69E-16 | -1.7417E-20 | 6.5082E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -0.25 |  | 0.001 | printed | text: 4:1 reduction ratio |
| bf | distance from mirror M4 to the wafer |  | 493.652606 | mm | 1.97 | printed | Table 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Mirror system for extreme ultraviolet light. Only the ring around the axis is sharp, so rays on
  the axis say little.
- The table starts with the distance from the mask to the entrance pupil (3022.6324) and goes back
  from there to mirror M1 (-1805). The object distance is the sum, 1217.6324.
- Fields: the ring on the wafer has the radii 52 to 53.5 mm.
- The light of a point in the ring stays within 0.45 µm. A change in the last printed digits of
  several numbers halves this, so it comes from rounding.
- The same tables are in US6262826B1.
- The table was read by an AI from the text of the patent and traced before it was taken.
