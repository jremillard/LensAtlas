# Mirror microscope objective for wafer inspection, NA 0.9, 150 nm, two-mirror example

- lens: US10309907B2/embodiment-4
- source: US10309907B2
- example: Tables 10 to 12, Fig. 9A, in text.md
- type: microscope objective, mirrors
- elements: 2
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- numerical_aperture: 0.9
- wavelength_um: 0.15
- reading: AI

## Description

A microscope objective of 2 mirrors by KLA-Tencor that looks for faults on wafers with light of 150
nm, from the patent "All reflective wafer defect inspection and review systems and methods". Mirrors
have no color error, so a wide range of deep ultraviolet light can be used at once.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The system has only mirrors.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 163.8 from surface 1.
- Stop: surface 2.
- Numerical aperture at the object 0.9.
- Field: object heights up to 0.04.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -143.765 | -117 | mirror |  |
| 2 | even asphere | -22.223 | 8510.789 | mirror | stop |
| 3 | sphere | infinity |  |  | image |

No glass.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.008929 | 1.43921E-10 | -9.23602E-16 | 1.84927E-18 | -2.16028E-22 | 1.46346E-26 | -5.16453E-31 | 9.66255E-36 |
| 2 | 0.344227 | 0 | -1.05082E-08 | 2.50151E-10 | -4.50642E-12 | 2.90172E-14 | -7.45921E-17 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image distance from the last mirror |  | 8510.789 | mm | 24.1 | printed | Tables 10 to 12 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Traced with the full numerical aperture of 0.9 (from 10 % of the aperture on), the light on the
  axis is sharp to 0.02 waves of 150 nm rms, after moving the object by 0.1 thousandths of a
  millimeter. So the whole table with its aspheric terms is right.
- Each mirror but the second has a hole in the middle, and the second one hides the middle of the
  beam.
- The table was read by an AI from the text of the patent and traced before it was taken.
