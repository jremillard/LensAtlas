# Oil immersion microscope objective for a smartphone microscope, 100x, NA 1.2

- lens: US11378792B2/table-7
- source: US11378792B2
- example: Numerical data 6, Table 7, in text.md
- type: microscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -100
- numerical_aperture: 1.2
- wavelength_um: 0.5876
- reading: AI

## Description

The oil immersion objective of a small microscope that is laid under a smartphone, by MIL-KIN Inc.,
from the patent "Optical system for microscope, and microscope in which same is used". It makes a
first image 100 times as large as the specimen; two more lens groups, one of them in the phone, take
it to the sensor.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 0.17 from surface 1, in a medium 1.52308.
- Stop: not given. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 1.2.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.23 | 1.51500 / 58.5 | cover glass, rear face; immersion oil behind it |
| 2 | infinity | 0.88 | 1.51633 / 64.1 |  |
| 3 | -0.867 | 0.08 | air |  |
| 4 | -7.059 | 1.53 | 1.64250 / 58.4 |  |
| 5 | -2.385 | 0.22 | air |  |
| 6 | 14.444 | 1.41 | 1.74950 / 35.3 |  |
| 7 | 4.55 | 2.15 | 1.49700 / 81.5 |  |
| 8 | -4.516 | 2.03 | air |  |
| 9 | 16.797 | 1.04 | 1.72825 / 28.5 |  |
| 10 | 4.005 | 1.72 | 1.50137 / 56.4 |  |
| 11 | -27.689 | 33.6 | air |  |
| 12 | infinity | 150 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | lateral magnification |  | -100 |  | 2 | printed | Table 8 |
| bf | paraxial image distance from the last surface |  | 150 | mm | 3 | printed | Table 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The calculated magnification is 99.7 and the image lies 149.6 behind the last plane, as printed
  (100 and 150).
- Up to the full numerical aperture of 1.2 the light on the axis meets within 0.1 waves, so the whole
  table is right.
- The specimen touches the front face of the cover glass, 0.17 mm thick.
- The surfaces are in the order of the patent, from the specimen; surface n here is surface n + 1
  there, for the patent counts the specimen.
- The table was read by an AI from the text of the patent and traced before it was taken.
