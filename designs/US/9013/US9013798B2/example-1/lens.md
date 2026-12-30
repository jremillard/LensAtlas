# Projection lens, 6 elements, None mm

- lens: US9013798B2/example-1
- source: US9013798B2
- example: Example 1, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: None
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Coretronic from the patent "Projection lens and optical engine". It has 6
elements with 4 aspheric surfaces. The focal length is None mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 181.26 | 2 | 1.492 / 57.44 | asphere |
| 2 | 8.44 | 16.07 | air | asphere |
| 3 | 47.72 | 5.04 | 1.743 / 49.34 |  |
| 4 | -29.95 | 7.93 | air |  |
| 5 | infinity | 11.43 | air | stop |
| 6 | -32.81 | 2.91 | 1.525 / 55.95 | asphere |
| 7 | -15.09 | 0.1 | air | asphere |
| 8 | -22.26 | 1.5 | 1.785 / 25.68 |  |
| 9 | 30.09 | 1.68 | air |  |
| 10 | 65.92 | 5.04 | 1.516 / 64.14 |  |
| 11 | -19.87 | 0.1 | air |  |
| 12 | 66.41 | 5.53 | 1.516 / 64.14 |  |
| 13 | -21 | 11.1629 | air |  |
| 14 | infinity | 16 | 1.589 / 61.27 | plane plate |
| 15 | infinity | 2 | air |  |
| 16 | infinity | 0.65 | 1.508 / 61.19 | plane plate |
| 17 | infinity | 0.303 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 63.81 | -1.546E-05 | -2.994E-07 | 2.9933E-09 | -6.724E-12 | -7.512E-14 | 3.9015E-16 |
| 2 | -0.8 | 2.3875E-05 | -3.127E-07 | -1.23E-08 | 3.631E-10 | -4.149E-12 | 1.7259E-14 |
| 6 | 0 | -1.135E-04 | -4.487E-07 | -1.733E-08 | -3.073E-12 | 3.7821E-12 | -6.854E-14 |
| 7 | 0 | -7.337E-06 | -3.901E-07 | -1.135E-08 | 5.3063E-11 | 3.6908E-13 | -1.752E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | distance of the paraxial image behind the last surface | object at infinity | 0.303 | mm | 0.2 | printed | Table 1, distance of S17 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Tables 7 and 8 give the same lens at working temperature: every value differs by a few
  ten-thousandths.
- Image distance: the patent prints a distance for the display and not for the screen. The screen is at
  a finite distance, so the image of an object at infinity lies a little in front of the display.
- The table was read by an AI from the text of the patent and traced before it was taken.
