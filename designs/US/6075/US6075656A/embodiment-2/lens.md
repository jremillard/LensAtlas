# Laser objective of two equal lenses, NA 1.1

- lens: US6075656A/embodiment-2
- source: US6075656A
- example: Tables 2A and 2B in text.md
- type: laser lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- numerical_aperture: 1.1
- half_field_deg: 2.07
- wavelength_um: 0.66
- reading: AI

## Description

Two equal plano-convex aspheric lenses, one behind the other, by Eastman Kodak. They are only about
0.3 mm wide and are for coupling laser diodes to fibers and for writing discs. Both lenses come from
one mold. The spot lies on the flat back face of the second lens, inside the glass. That gives an
aperture above 1; the light reaches a disc within a fraction of a wavelength of the glass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 660 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0.8889 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.12.
- Half field: 2.07 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.12508 | 0.11 | 1.836 | element 1, asphere |
| 2 | infinity | 0.01 | air |  |
| 3 | 0.12508 | 0.11 | 1.836 | element 2, asphere |
| 4 | infinity | 0 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 8.06104E+01 | -3.2853E+04 | 3.15073E+06 | -1.26528E+08 |
| 3 | 0 | 8.06104E+01 | -3.2853E+04 | 3.15073E+06 | -1.26528E+08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image distance from the last surface |  | 0 | mm | 0.005 | printed | Table 2A in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the table of the image quality has the field angles 0 and 2.07 degrees.
- Glass SF57, with the printed index at 660 nm. The text calls the lens a second embodiment.
- The numerical aperture is printed for the image, 1.10. A real ray that leaves the object with 0.12
  arrives with it. The magnification is -0.1166.
- The image distance is given in air behind the last face; the printed one is 0.
- The table was read by an AI from the text of the patent and traced before it was taken.
