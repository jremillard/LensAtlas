# Projection lens for a television tube, 65.9831 mm, F/1.0055

- lens: US5440429A/table-2
- source: US5440429A
- example: Table 2, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 65.9831
- f_number: 1.0055
- wavelength_um: 0.5876
- reading: AI

## Description

A fast wide-angle lens for a television set with projection from behind, by Samsung. It throws the
picture of a bright one-color tube on a screen. Weak aspheric plastic lenses correct the errors, two
strong glass lenses share the work, and the last lens closes the cooling liquid in front of the
tube. The table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 836.05 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.9354 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.8528 | 5.17 | 1.492 / 57.1 | asphere |
| 2 | 115.4313 | 15.2235 | air | asphere |
| 3 | 268.6895 | 12.54 | 1.517 / 64.2 |  |
| 4 | -84.1134 | 0.2278 | air |  |
| 5 | 53.6743 | 4.4 | 1.492 / 57.1 | asphere |
| 6 | 53.182 | 9.7429 | air | asphere |
| 7 | 91.9917 | 12.22 | 1.517 / 64.2 |  |
| 8 | -116.1214 | 27.872 | air |  |
| 9 | -43.7656 | 3.3 | 1.492 / 57.1 | asphere |
| 10 | -38 | 10 | 1.487 / 50.0 | cooling liquid, asphere |
| 11 | infinity | 13.1 | 1.551 | front plate of the tube |
| 12 | -350 | 0 | air |  |

Materials are index / Abbe number; a number alone is the index. 1.492 / 57.1 is acrylic.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -8.21038 | 1.5942E-07 | -4.17483E-09 | 1.31097E-12 | 6.48622E-17 |
| 2 | -2.816124 | 2.37888E-07 | -1.70578E-09 | 1.83921E-13 | 3.38065E-16 |
| 5 | 1.08905 | -2.20686E-06 | 1.28304E-09 | 8.05101E-13 | -9.55977E-17 |
| 6 | -5.422146 | 1.0331E-06 | 1.0498E-09 | 7.33517E-14 | 1.21302E-15 |
| 9 | 0.995996 | -1.5484E-05 | 3.69942E-08 | -5.21292E-11 | 3.0678E-14 |
| 10 | 0.1 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 65.9831 | mm | 0.99 | printed | Table 2C |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric equation of the patent has K + 1, so K is the usual conic constant.
- Object: the distance of the screen is not printed. It is chosen so that the paraxial image lies on
  the last surface, where the phosphor of the tube is.
- The focal length comes out 1.2 % from the printed one. The indices are for the d line; the tube of
  a television projector is usually green, where they are a little higher.
- The table was read by an AI from the text of the patent and traced before it was taken.
