# Projection lens, 8 elements, 1 mm

- lens: US8320048B2/example-5
- source: US8320048B2
- example: Example 5, in text.md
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

- Object at a distance of 111.59 from surface 1.
- Stop: surface 5.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.89 | 1.38 | 1.491 / 57.6 | asphere |
| 2 | -11.401 | 2.42 | air | asphere |
| 3 | 135.012 | 0.45 | 1.804 / 46.6 |  |
| 4 | 3.791 | 7.13 | air |  |
| 5 | infinity | 0.69 | air | mask, stop |
| 6 | 21.734 | 2.16 | 1.8467 / 23.8 |  |
| 7 | -4.436 | 0.05 | air |  |
| 8 | -3.466 | 0.63 | 1.804 / 46.6 |  |
| 9 | 2.102 | 2.41 | 1.5174 / 52.4 |  |
| 10 | -4.642 | 0.87 | air |  |
| 11 | 11.342 | 1.63 | 1.4875 / 70.2 |  |
| 12 | -3.961 | 0.11 | air |  |
| 13 | 9.301 | 0.32 | 1.8467 / 23.8 |  |
| 14 | 2.679 | 1.89 | 1.5891 / 61.1 |  |
| 15 | -10.65 | 4.84 | air |  |
| 16 | infinity | 0.35 | 1.4875 / 70.2 | plane plate |
| 17 | infinity | -0.005938023 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1 | 3.35914E-02 | -1.88913E-03 | 8.87693E-05 | -6.99848E-05 | 9.46003E-06 | -2.07275E-06 | 8.57055E-07 | -1.48805E-07 | 1.09866E-08 | -2.90649E-10 |
| 2 | -1 | 1.773E-02 | 4.59329E-03 | -9.11225E-04 | -3.11391E-05 | 4.78513E-06 | 1.81631E-07 | 2.92057E-07 | -6.42046E-08 | 4.69994E-09 | -1.16483E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 9 |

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
