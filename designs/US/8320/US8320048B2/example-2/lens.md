# Projection lens, 6 elements, 1 mm

- lens: US8320048B2/example-2
- source: US8320048B2
- example: Example 2, in text.md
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

- Object at a distance of 113.44 from surface 1.
- Stop: not given in the text. Use surface 5. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.621 | 1.57 | 1.491 / 57.6 | asphere |
| 2 | -5.413 | 2.5 | air | asphere |
| 3 | -37.638 | 0.41 | 1.7292 / 54.7 |  |
| 4 | 2.777 | 7.19 | air |  |
| 5 | 7.51 | 1.95 | 1.6318 / 23.2 | asphere |
| 6 | 13.669 | 1.69 | air | asphere |
| 7 | 44.503 | 1.25 | 1.497 / 81.5 |  |
| 8 | -2.579 | 0.1 | air |  |
| 9 | 8.792 | 0.29 | 1.9037 / 31.3 |  |
| 10 | 2.667 | 1.56 | 1.4388 / 94.9 |  |
| 11 | -4.141 | 4.61 | air |  |
| 12 | infinity | 0.31 | 1.4875 / 70.2 | plane plate |
| 13 | infinity | -0.000693959 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1 | 5.20081E-02 | -1.87581E-03 | -6.65711E-05 | -1.44665E-04 | 2.4492E-05 | -3.4268E-06 | 1.62289E-06 | -3.39722E-07 | 2.86882E-08 | -8.35394E-10 |
| 2 | -1 | 1.90144E-02 | 1.35013E-02 | -1.9454E-03 | -1.51362E-04 | 5.80872E-06 | 1.41757E-06 | 8.03928E-07 | -1.62478E-07 | 1.22725E-08 | -3.34799E-10 |
| 5 | 0 | 0 | 7.034E-03 | 0 | 1.09608E-02 | 0 | -6.68518E-03 | 0 | 1.52312E-03 | 0 | 0 |
| 6 | 0 | 0 | 3.50423E-02 | 0 | -4.10959E-04 | 0 | 6.42895E-03 | 0 | -8.26772E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length is 1.
- The text gives the F-number and the half field for three examples together: F/2.00 to F/2.40 and
  55.5 to 55.8 degrees.
- Lengths have two decimals only at a focal length of 1, so the image is calculated less sharp than
  it was designed.
- Stop: the text says that the display side is telecentric. Rays that leave the display parallel to
  the axis cross the axis near this place, and with the stop at this surface the picture is sharp
  over the whole field.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
