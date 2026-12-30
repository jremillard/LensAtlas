# Projection lens, 8 elements, 1 mm

- lens: US8320048B2/example-4
- source: US8320048B2
- example: Example 4, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujifilm from the patent "Projection lens and projection-type display apparatus
using the lens". It has 8 elements with 2 aspheric surfaces. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 113.75 from surface 1.
- Stop: 1.22 behind surface 5, calculated.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.37 | 1.19 | 1.491 / 57.6 | asphere |
| 2 | -7.366 | 4.14 | air | asphere |
| 3 | 68.327 | 0.46 | 1.804 / 46.6 |  |
| 4 | 3.461 | 8.27 | air |  |
| 5 | 16.618 | 2.05 | 1.8081 / 22.8 |  |
| 6 | -3.406 | 0.01 | air |  |
| 7 | -3.268 | 0.65 | 1.8348 / 42.7 |  |
| 8 | 2.235 | 1.24 | 1.5174 / 52.4 |  |
| 9 | -6.55 | 1.79 | air |  |
| 10 | 13.392 | 1.53 | 1.497 / 81.5 |  |
| 11 | -3.893 | 0.11 | air |  |
| 12 | 9.062 | 0.33 | 1.8467 / 23.8 |  |
| 13 | 2.918 | 1.84 | 1.5891 / 61.1 |  |
| 14 | -10.177 | 5.49 | air |  |
| 15 | infinity | 0.35 | 1.4875 / 70.2 | plane plate |
| 16 | infinity | -0.001288178 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1 | 3.97027E-02 | -2.09747E-03 | 1.23101E-04 | -7.38833E-05 | 7.41497E-06 | -1.66737E-06 | 7.6302E-07 | -1.28059E-07 | 9.06499E-09 | -2.35246E-10 |
| 2 | -1 | 2.38923E-02 | 4.95757E-03 | -9.10329E-04 | -3.87022E-05 | 4.04932E-06 | 2.66523E-07 | 2.64722E-07 | -5.57573E-08 | 3.87789E-09 | -9.42789E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length is 1.
- The text gives the F-number and the half field for three examples together: F/2.00 to F/2.40 and
  57.5 to 58.0 degrees.
- Lengths have two decimals only at a focal length of 1, so the image is calculated less sharp than
  it was designed.
- Stop: the text says that the display side is telecentric. The stop is put where a ray that is
  parallel to the axis there crosses the axis.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
