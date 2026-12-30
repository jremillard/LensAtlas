# Camera lens, 3 elements, 4.6 mm, f/2.4

- lens: US7006305B2/embodiment-2
- source: US7006305B2
- example: Embodiment 2, numerical data 2 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.6
- f_number: 2.4
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Corporation from the patent "Image forming optical system and electronic
instrument using the same". It has 3 elements and 5 aspheric surfaces. The focal length is 4.6 mm at
f/2.4, with a half field of 31 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.19 | 1.04 | 1.5831 / 59.4 | element 1, asphere |
| 2 | 5.85 | 0.44 | air |  |
| 3 | infinity | 0.76 | air | stop |
| 4 | -1.5 | 1.23 | 1.5256 / 56.4 | element 2, asphere |
| 5 | -1.02 | 0.1 | air | asphere |
| 6 | -25.93 | 1.46 | 1.5839 / 30.2 | element 3, asphere |
| 7 | 2.95 | 1.56 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0.10272 | 1.9376E-03 | 7.2822E-04 |
| 4 | 1.0172 | -8.5104E-02 | 0 |
| 5 | -0.77974 | 3.1554E-02 | -2.0397E-02 |
| 6 | -118.98 | 2.74E-03 | 0 |
| 7 | -15.198 | -2.3321E-02 | 9.9319E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.6 | mm | 0.0184 | printed | Embodiment 2, numerical data 2 in text.md |
| bf | paraxial focus from the last surface |  | 1.56 | mm | 0.1 | printed | Embodiment 2, numerical data 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length is printed with two digits after rounding; the table gives a slightly different
  value.
- K of surface 4 is printed as 1.0172 x 10^-1; 10^0 is used, the size in the other embodiments: the
  light spot on the axis falls from 65 to 3 micrometers.
- The radius of surface 2 is printed as 8.55, the value of embodiment 1. It cannot be right: the
  focal length would be 4.25 instead of 4.6 and the image distance 1.15 instead of 1.56. The value
  5.85 used here is calculated from the condition value (r1r + r2f)/(r1r - r2f) = 0.59 of table 1
  (5.73 to 5.91); it also gives the focal length, the image distance and f1/f23 = 0.48.
- The coefficients of surface 5 are printed with 10^2 instead of 10^-2 (the minus sign of the
  exponent is missing); with 10^2 the light does not come together.
- The table was read by an AI from the text of the patent and traced before it was taken.
