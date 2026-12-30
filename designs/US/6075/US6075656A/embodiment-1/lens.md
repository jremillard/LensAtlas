# Laser objective of two equal lenses, NA 0.83

- lens: US6075656A/embodiment-1
- source: US6075656A
- example: Tables 1A and 1B in text.md
- type: laser lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- numerical_aperture: 0.83
- half_field_deg: 1.48
- wavelength_um: 0.66
- reading: AI

## Description

Two equal plano-convex aspheric lenses, one behind the other, by Eastman Kodak. They are only about
0.3 mm wide and are for coupling laser diodes to fibers and for writing discs. Both lenses come from
one mold. The spot lies in air 0.03 mm behind the lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 660 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1.02056 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.12.
- Half field: 1.48 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.1511 | 0.11 | 1.723447 | element 1, asphere |
| 2 | infinity | 0.029435 | air |  |
| 3 | 0.1511 | 0.11 | 1.723447 | element 2, asphere |
| 4 | infinity | 0.03 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -3.29875E+01 | -7.1402E+02 | -5.82805E+03 | -3.1375E+06 |
| 3 | 0 | -3.29875E+01 | -7.1402E+02 | -5.82805E+03 | -3.1375E+06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image distance from the last surface |  | 0.03 | mm | 0.003 | printed | Table 1A in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the table of the image quality has the field angles 0 and 1.48 degrees.
- Glass TAC4, with the printed index at 660 nm. At 670 nm it is 1.722924, at 650 nm 1.723993.
- The numerical aperture is printed for the image, 0.83. A real ray that leaves the object with 0.12
  arrives with it. The magnification is -0.1421.
- Real rays meet within 0.0005 mm of the printed image. This proves the aspheric terms.
- The table was read by an AI from the text of the patent and traced before it was taken.
