# Projection lens for a television tube, 78.0278 mm, F/1.012

- lens: US5440429A/table-4
- source: US5440429A
- example: Table 4, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 78.02777
- f_number: 1.012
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

- Object at a distance of 828.49 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.3577 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.6702 | 5.17 | 1.492 / 57.1 | asphere |
| 2 | 85.1557 | 16.506 | air | asphere |
| 3 | -587.5936 | 6.17 | 1.492 / 57.1 | asphere |
| 4 | -296.0681 | 0.1 | air | asphere |
| 5 | 69.1831 | 22.04 | 1.517 / 64.2 |  |
| 6 | -165.8506 | 12.5647 | air |  |
| 7 | 85.8328 | 4 | 1.492 / 57.1 | asphere |
| 8 | 67.7547 | 4.478 | air | asphere |
| 9 | 370.7782 | 11.72 | 1.517 / 64.2 |  |
| 10 | -91.4903 | 26.6999 | air |  |
| 11 | -35.8282 | 4.1 | 1.492 / 57.1 | asphere |
| 12 | -43 | 10 | 1.423 / 50.0 | cooling liquid, asphere |
| 13 | infinity | 13.1 | 1.551 | front plate of the tube |
| 14 | -350 | 0 | air |  |

Materials are index / Abbe number; a number alone is the index. 1.492 / 57.1 is acrylic.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -11.977921 | 1.05381E-06 | -2.94018E-09 | 1.24525E-12 | -1.75007E-16 |
| 2 | -5.861024 | 1.86947E-07 | -8.9431E-10 | 6.59977E-13 | -1.34961E-16 |
| 3 | 12.982876 | 9.3304E-07 | 5.17732E-10 | 5.81935E-14 | -1.13694E-16 |
| 4 | -9.763245 | 1.19932E-07 | 1.77207E-10 | 1.32072E-13 | -7.52111E-17 |
| 7 | -3.887679 | -3.47931E-06 | -9.10467E-10 | 1.18679E-12 | -2.28174E-16 |
| 8 | -2.882595 | -2.33934E-06 | -5.71079E-10 | 1.185E-12 | -1.69237E-16 |
| 11 | -0.460713 | 0 | 0 | 0 | 0 |
| 12 | -0.15 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 78.02777 | mm | 1.17 | printed | Table 4C |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric equation of the patent has K + 1, so K is the usual conic constant.
- Surface 9: the patent prints the radius 730.7782. With 370.7782, two digits changed about, the
  focal length comes out 1.3 % too long like in the other lenses of this patent, not 5.6 %, and the
  light on the axis comes together (about 10 instead of 33 wavelengths). So this is taken.
- Object: the distance of the screen is not printed. It is chosen so that the paraxial image lies on
  the last surface, where the phosphor of the tube is.
- The focal length comes out 1.3 % from the printed one. The indices are for the d line; the tube of
  a television projector is usually green, where they are a little higher.
- The table was read by an AI from the text of the patent and traced before it was taken.
