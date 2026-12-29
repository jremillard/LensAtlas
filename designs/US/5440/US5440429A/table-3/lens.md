# Projection lens for a television tube, 80.6098 mm, F/0.9919

- lens: US5440429A/table-3
- source: US5440429A
- example: Table 3, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 80.6098
- f_number: 0.9919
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

- Object at a distance of 713.81 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.8302 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 77.9439 | 6.17 | 1.492 / 57.1 | asphere |
| 2 | 85.9769 | 28.6057 | air | asphere |
| 3 | 91.9486 | 20.04 | 1.517 / 64.2 |  |
| 4 | -157.2398 | 2.4196 | air |  |
| 5 | 59.9102 | 5.4 | 1.492 / 57.1 | asphere |
| 6 | 57.4164 | 8.7941 | air | asphere |
| 7 | -6284.4831 | 12.22 | 1.517 / 64.2 |  |
| 8 | -80.2058 | 40.9399 | air |  |
| 9 | -62.8213 | 4.1 | 1.492 / 57.1 | asphere |
| 10 | -50 | 10 | 1.487 / 50.0 | cooling liquid, asphere |
| 11 | infinity | 13.1 | 1.551 | front plate of the tube |
| 12 | -350 | 0 | air |  |

Materials are index / Abbe number; a number alone is the index. 1.492 / 57.1 is acrylic.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -14.41038 | 2.11304E-06 | -3.18374E-09 | 1.35516E-12 | -1.86997E-16 |
| 2 | -3.581048 | 1.00733E-07 | -1.34217E-09 | 6.90624E-13 | -4.21295E-17 |
| 5 | -0.472904 | -4.69588E-07 | -1.04153E-09 | -8.98128E-13 | 4.31881E-16 |
| 6 | -0.354117 | 5.07524E-08 | -1.07603E-09 | -1.09049E-12 | 5.708E-16 |
| 9 | 1.161942 | -6.1454E-06 | 8.77725E-09 | -5.6343E-12 | 1.47918E-15 |
| 10 | -0.3 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 80.6098 | mm | 1.21 | printed | Table 3C |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric equation of the patent has K + 1, so K is the usual conic constant.
- Object: the distance of the screen is not printed. It is chosen so that the paraxial image lies on
  the last surface, where the phosphor of the tube is.
- The focal length comes out 1.2 % from the printed one. The indices are for the d line; the tube of
  a television projector is usually green, where they are a little higher.
- The table was read by an AI from the text of the patent and traced before it was taken.
