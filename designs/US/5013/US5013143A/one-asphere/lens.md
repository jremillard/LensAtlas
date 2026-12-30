# Single plastic lens for optical discs with one aspheric surface, 4.5 mm

- lens: US5013143A/one-asphere
- source: US5013143A
- example: Text after the table, in text.md
- type: optical disc lens
- elements: 1
- surfaces: sphere, even asphere
- materials: refractive index
- configurations: 1
- object: infinity
- wavelength_um: 0.78
- reading: AI

## Description

An acrylic lens of one element for reading compact discs, by Combined Optical Industries. Only the
front is aspheric. The back is a sphere, which is easier to make.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 4.4.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.00004423 | 3 | 1.4848 | asphere |
| 2 | -3.6237 | 3.39803 | air |  |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1 | -4.97077925E-03 | -6.44283909E-04 | -4.63956166E-05 | -1.9820183E-06 | 1.38707138E-08 | 1.016854E-08 | 1.26126874E-09 | -1.80280027E-11 | 7.51358007E-11 | 1.97870162E-11 | 2.8968256E-12 | -2.00331516E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image behind the last surface |  | 3.39803 | mm | 0.0136 | printed | BVFL in the text after the table, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The terms A4 and A8 are printed without a minus sign. With minus signs the light comes together
  within 0.06 wavelengths for a beam of 3.9 mm and 1.0 for the full 4.4 mm; as printed it is more
  than 100.
- The term A18 is printed as a second "A10".
- The table was read by an AI from the text of the patent and traced before it was taken.
