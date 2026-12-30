# Camera lens, 2 elements, 26.473 mm

- lens: US5666234A/example-3
- source: US5666234A
- example: Example 3 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 26.473
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for simple cameras by Fuji Photo Optical, from the patent "Two-element optical system for
photographic cameras". It has two weak plastic lenses with the stop behind them. The film is bent to
match the curved picture.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.1 behind surface 4, as printed in the patent.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.662 | 1.731 | 1.492 / 57.6 | element 1, asphere |
| 2 | -53.895 | 2.123 | air |  |
| 3 | -4.24 | 1.323 | 1.492 / 57.6 | element 2, asphere |
| 4 | -4.028 | 26.728 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -43.1631 | 5.1004E-05 | 8.5984E-06 | -1.8259E-07 | -9.4944E-13 |
| 3 | 0.86189 | 6.6295E-04 | 2.05E-04 | -7.1518E-10 | -9.6342E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26.473 | mm | 0.106 | printed | Example 3 in text.md |
| bf | paraxial focus from the last surface |  | 26.728 | mm | 0.06 | printed | Example 3 in text.md |
| f_front | focal length of the front element |  | 43.861 | mm | 0.175 | printed | Example 3 in text.md |
| f_rear | focal length of the rear element |  | 53.515 | mm | 0.214 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The constant K of the patent is 1 for a sphere: with it the light is sharp. The conic constant
  here is one less.
- The film is bent with a radius of 100 mm, hollow towards the lens.
- The space 2 is printed 3.123 mm. The focal lengths of both lenses fit, but the whole is 1.1
  percent too long. With 2.123 mm both the focal length and the image distance fit, so this value is
  used.
- The table was read by an AI from the text of the patent and traced before it was taken.
