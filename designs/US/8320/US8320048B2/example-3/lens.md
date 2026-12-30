# Projection lens, 6 elements, 1 mm

- lens: US8320048B2/example-3
- source: US8320048B2
- example: Example 3, in text.md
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

- Object at a distance of 112.87 from surface 1.
- Stop: 0.205 behind surface 7, calculated.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.919 | 1.25 | 1.491 / 57.6 | asphere |
| 2 | -5.748 | 2.88 | air | asphere |
| 3 | -95.171 | 0.41 | 1.713 / 53.9 |  |
| 4 | 2.783 | 3.59 | air |  |
| 5 | infinity | 4.8 | 1.5163 / 64.1 | plane plate |
| 6 | infinity | 0.62 | air |  |
| 7 | 12.284 | 1.98 | 1.8467 / 23.8 | asphere |
| 8 | 30.325 | 2.15 | air | asphere |
| 9 | -169.476 | 1.07 | 1.497 / 81.5 |  |
| 10 | -3.481 | 0.1 | air |  |
| 11 | 9.239 | 0.29 | 1.8467 / 23.8 |  |
| 12 | 3.081 | 0.01 | air |  |
| 13 | 3.076 | 1.59 | 1.5163 / 64.1 |  |
| 14 | -4.364 | 4.37 | air |  |
| 15 | infinity | 0.53 | 1.4875 / 70.2 | plane plate |
| 16 | infinity | 0.002260206 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1 | 5.84977E-02 | -7.39995E-03 | 1.19496E-03 | -1.81294E-04 | 6.14067E-06 | -3.50686E-06 | 2.1226E-06 | -3.86485E-07 | 3.01796E-08 | -8.83288E-10 |
| 2 | -1 | 2.24349E-02 | 1.24117E-02 | -2.05302E-03 | -1.35367E-04 | 9.26551E-06 | 1.65931E-06 | 8.12913E-07 | -1.79551E-07 | 1.29104E-08 | -3.53993E-10 |
| 7 | 0 | 0 | -2.13273E-03 | 0 | 2.51331E-02 | 0 | -2.62955E-02 | 0 | 9.84411E-03 | 0 | 0 |
| 8 | 0 | 0 | 1.72297E-02 | 0 | -6.2329E-03 | 0 | 1.00535E-02 | 0 | -4.07938E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length is 1.
- The text gives the F-number and the half field for three examples together: F/2.00 to F/2.40 and
  55.5 to 55.8 degrees.
- Lengths have two decimals only at a focal length of 1, so the image is calculated less sharp than
  it was designed.
- Stop: the text says that the display side is telecentric. The stop is put where a ray that is
  parallel to the axis there crosses the axis.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
