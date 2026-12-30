# Projection lens, 8 elements, 1 mm

- lens: US8320048B2/example-6
- source: US8320048B2
- example: Example 6, in text.md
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

- Object at a distance of 112.25 from surface 1.
- Stop: surface 13.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.437 | 1.34 | 1.491 / 57.6 | asphere |
| 2 | -13.212 | 4.6 | air | asphere |
| 3 | 46.534 | 0.45 | 1.804 / 46.6 |  |
| 4 | 2.907 | 2.82 | air |  |
| 5 | infinity | 5.35 | 1.5163 / 64.1 | plane plate |
| 6 | infinity | 0.69 | air |  |
| 7 | 14.206 | 2.02 | 1.8467 / 23.8 |  |
| 8 | -3.305 | 0.01 | air |  |
| 9 | -3.368 | 0.64 | 1.8348 / 42.7 |  |
| 10 | 2.054 | 0.01 | air |  |
| 11 | 2.058 | 1.12 | 1.4875 / 70.2 |  |
| 12 | -4.818 | 0.64 | air |  |
| 13 | infinity | 1.51 | air | mask, stop |
| 14 | 21.199 | 1.28 | 1.497 / 81.5 |  |
| 15 | -3.88 | 0.11 | air |  |
| 16 | 9.683 | 0.32 | 1.8467 / 23.8 |  |
| 17 | 3.305 | 0.01 | air |  |
| 18 | 3.316 | 1.71 | 1.5163 / 64.1 |  |
| 19 | -6.258 | 5.26 | air |  |
| 20 | infinity | 0.56 | 1.4875 / 70.2 | plane plate |
| 21 | infinity | -0.02618677 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1 | 2.87398E-02 | -1.02343E-03 | 1.73097E-04 | -8.55419E-05 | 7.0632E-06 | -1.7981E-06 | 8.63567E-07 | -1.45276E-07 | 1.03549E-08 | -2.72319E-10 |
| 2 | -1 | 1.68641E-02 | 5.21021E-03 | -8.75568E-04 | -3.37791E-05 | 4.40447E-06 | 1.29584E-07 | 2.67821E-07 | -5.95356E-08 | 4.42969E-09 | -1.09137E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 11 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length is 1.
- The text gives the F-number and the half field for three examples together: F/2.00 to F/2.40 and
  57.5 to 58.0 degrees.
- Lengths have two decimals only at a focal length of 1, so the image is calculated less sharp than
  it was designed.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
