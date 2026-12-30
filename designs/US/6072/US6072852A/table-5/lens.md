# Five-mirror projection system for extreme ultraviolet light, NA 0.18, 1/4x

- lens: US6072852A/table-5
- source: US6072852A
- example: Tables 5 to 7 (FIG. 1), in text.md
- type: lithography, mirrors
- elements: 5
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1067.797
- magnification: -0.25
- numerical_aperture: 0.18
- object_field_mm: 211
- wavelength_um: 0.0134
- reading: AI

## Description

Projection system for chip making at 13.4 nm, designed for lines of 50 nm. Five mirrors instead of
four allow a larger numerical aperture. As the number of mirrors is odd, mask and wafer lie on the
same side of the system.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The wavelength is 13.4 nm. There is no glass.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 351.14151 from surface 1.
- Stop: surface 4.
- Numerical aperture at the object 0.045.
- Fields, object height in mm, in y: 208, 211, 214. They lie in a ring around the axis.
- Image: surface 6, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -1277.3186526843 | -292.381122 | mirror | Mirror M1 |
| 2 | even asphere | -417.6341858639 | 504.794891 | mirror | Mirror M2 |
| 3 | even asphere | -757.3290518998 | -496.445439 | mirror | Mirror M3 |
| 4 | even asphere | -448.0969323284 | 193.582965 | mirror | Mirror M4 |
| 5 | even asphere | -392.0261873493 | -260.692804 | mirror | Mirror M5 |
| 6 | sphere | infinity |  |  | image |

All surfaces are mirrors.

| surface | K | A6 | A8 |
|---|---|---|---|
| 1 | 1.626111 | 3.4982E-16 | -7.10116E-22 |
| 2 | 0.339465 | 5.75903E-15 | 9.51256E-20 |
| 3 | 0.026174 | 1.14397E-17 | 7.74632E-23 |
| 4 | 2.592761 | -9.00925E-15 | -2.72277E-19 |
| 5 | 0.346595 | -9.70172E-16 | -1.56756E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -1067.797 | mm | 4.27 | printed | Table 7 |
| magnification | magnification |  | -0.25 |  | 0.001 | printed | Table 7: paraxial reduction ratio 0.25 |
| bf | distance from mirror M5 to the wafer |  | 260.692804 | mm | 1.04 | printed | Table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Mirror system for extreme ultraviolet light. Only the ring around the axis is sharp, so rays on
  the axis say little.
- The aperture stop is on mirror M4, as the text says.
- The row of A(1) has lost its name in the table. It is the first row.
- Fields: the ring on the mask has the radius 211 mm, and the ring on the wafer is 1.5 mm wide.
- With the chief ray through the middle of the stop, the light of a point in the ring stays within
  0.02 µm at the best focus, 1 µm from the plane of the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
