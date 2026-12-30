# Three-mirror projection system for soft X-rays, NA 0.05, 1/4x

- lens: US5353322A/lens-system-70
- source: US5353322A
- example: Lens system 70 (FIG. 5), in text.md
- type: lithography, mirrors
- elements: 3
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.05
- object_field_mm: 170
- wavelength_um: 0.013
- reading: AI

## Description

An early projection system for chip making with soft X-rays, by General Signal. Three mirrors,
concave, convex and concave, image a reflecting mask four times smaller on the wafer. Mask and wafer
are on the same side of the mirrors. It images a field of 17 x 34 mm at once, without scanning.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The text speaks of soft X-rays and gives no wavelength for these systems. 13 nm is taken; for
  mirrors it changes nothing.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1050.68192 from surface 1.
- Stop: 150 behind surface 2, calculated.
- Numerical aperture at the object 0.0125.
- Fields, object height in mm, in y: 140, 170, 200. They lie on one side of the axis.
- Image: surface 4, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -1677.12471 | -1000.68192 | mirror | mirror M3 |
| 2 | even asphere | -465.71905 | 470.09455 | mirror | mirror M2 |
| 3 | even asphere | -638.2328 | -572.19813 | mirror | mirror M1 |
| 4 | sphere | infinity |  |  | image |

All surfaces are mirrors.

| surface | K | A6 | A8 |
|---|---|---|---|
| 1 | 0.44106 | -2.9907E-19 | -1.3932E-24 |
| 2 | 3.3222 | 9.01E-14 | -2.6372E-17 |
| 3 | 0.12707 | -4.255E-16 | 2.3984E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | distance from mirror M1 to the wafer |  | 572.19813 | mm | 2.29 | printed | table, T_0 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the wafer to the mask. Here the light starts at the mask, so the order is
  turned round: surface 1 is mirror M3 of the patent.
- The text places a real stop behind mirror M2 (seen from the mask), where the chief rays cross the
  axis, but gives no distance. The one here makes the image sharpest over the field.
- The field is not in the table. The heights are those where the image is sharp. There the chief ray
  at the mask is tilted by 3 to 5 degrees; the text says about 7.
- The magnification of 1/4 is calculated from the table. The text does not print it for these two
  systems.
- Mirror system for extreme ultraviolet light. Only the ring around the axis is sharp, so rays on
  the axis say little.
- The table was read by an AI from the text of the patent and traced before it was taken.
