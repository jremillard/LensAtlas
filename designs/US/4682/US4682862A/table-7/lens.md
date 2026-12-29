# Projection lens for a television tube, 56.427 mm, F/1

- lens: US4682862A/table-7
- source: US4682862A
- example: Table VII, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 56.427
- f_number: 1.0
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens for projection television, by U.S. Precision Lens. It throws the picture of a
bright one-color tube on a screen. A weak front lens with aspheres corrects the errors of the wide
beam, a strong double convex lens does the work, and a negative lens at the tube flattens the field.
The table runs from the screen to the tube. A weak bent lens near the strong one corrects the light
far from the axis.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 588.56 from surface 1.
- Stop: 1.4 behind surface 5, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.933 | 7.7 | 1.492 / 57.1 | asphere |
| 2 | 98.14 | 5.569 | air | asphere |
| 3 | -65.901 | 5.5 | 1.492 / 57.1 | asphere |
| 4 | -113.517 | 0.098 | air | asphere |
| 5 | 54.79 | 7 | 1.589 / 61.3 |  |
| 6 | 123.758 | 0.88 | air |  |
| 7 | 95.292 | 11 | 1.589 / 61.3 |  |
| 8 | -99.491 | 14.405 | air |  |
| 9 | -97.613 | 7.7 | 1.492 / 57.1 | asphere |
| 10 | -50.253 | 18.735 | air | asphere |
| 11 | -29.649 | 6 | 1.527 / 50.0 | glass of the tube or window |
| 12 | -38.521 | 5 | 1.412 / 50.0 | cooling liquid |
| 13 | -350 | 6 | 1.527 / 50.0 | glass of the tube or window |
| 14 | -350 | 0 | air |  |

Materials are index / Abbe number. 1.491 / 57.2 and 1.492 / 57.1 are acrylic.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -3.695E-06 | -5.293E-09 | -2.771E-12 | 1.523E-15 | 1.983E-18 | -2.673E-22 |
| 2 | 0 | -4.269E-06 | -4.995E-09 | 1.199E-12 | 2.761E-15 | 5.775E-19 | -1.528E-21 |
| 3 | 0 | 3.864E-06 | 9.202E-12 | 9.401E-14 | -8.897E-17 | -1.929E-19 | -5.911E-22 |
| 4 | -1 | 4.943E-06 | 1.064E-09 | -2.424E-12 | -1.442E-15 | 1.528E-18 | 2.049E-22 |
| 9 | 0 | -2.987E-06 | 9.284E-10 | -1.053E-11 | 1.014E-14 | 2.234E-17 | -2.144E-20 |
| 10 | 0.01 | 1.387E-06 | -1.133E-09 | 1.706E-12 | 2.638E-15 | 2.175E-18 | 6.418E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 56.427 | mm | 0.68 | printed | Table VII |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K is the usual conic constant; D, E, F, G, H and I of the patent belong to r to the power 4, 6, 8,
  10, 12 and 14.
- Object: the distance of the screen is not printed. It is chosen so that the paraxial image lies on
  the last surface, where the phosphor of the tube is.
- The focal length comes out 0.5 % from the printed one. The indices are for the d line; the tube of
  a television projector is usually green, where they are a little higher.
- The table was read by an AI from the text of the patent and traced before it was taken.
