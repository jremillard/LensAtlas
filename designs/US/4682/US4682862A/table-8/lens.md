# Projection lens for a television tube, 98.82 mm, F/1

- lens: US4682862A/table-8
- source: US4682862A
- example: Table VIII, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 98.82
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

- Object at a distance of 1749.6 from surface 1.
- Stop: 33.7 behind surface 2, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.57 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.286 | 13.465 | 1.492 / 57.1 | asphere |
| 2 | 128.606 | 42.13 | air | asphere |
| 3 | 79.674 | 25 | 1.589 / 61.3 |  |
| 4 | -196.859 | 0.129 | air |  |
| 5 | 140.851 | 9.618 | 1.492 / 57.1 | asphere |
| 6 | 102.345 | 17.426 | air | asphere |
| 7 | 2062.61 | 13.465 | 1.492 / 57.1 | asphere |
| 8 | -591.273 | 34.784 | air | asphere |
| 9 | -45.51 | 6 | 1.527 / 50.0 | glass of the tube or window |
| 10 | -52.168 | 7 | 1.412 / 50.1 | cooling liquid |
| 11 | infinity | 0 | air |  |

Materials are index / Abbe number. 1.491 / 57.2 and 1.492 / 57.1 are acrylic.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -4.429E-07 | -2.2E-10 | -3.848E-14 | 4.231E-18 | 1.711E-21 | 9.494E-26 |
| 2 | 0 | -1.855E-07 | -2.64E-10 | -1.504E-14 | 1.099E-17 | 8.605E-22 | 5.953E-27 |
| 5 | -1 | 4.228E-08 | -3.414E-10 | 3.82E-14 | 2.441E-17 | -2.225E-22 | -5.386E-24 |
| 6 | 0 | 2.867E-07 | -2.947E-10 | -6.147E-15 | 3.124E-17 | 8.326E-21 | -3.545E-24 |
| 7 | 0 | -2.38E-07 | -4.064E-10 | -1.984E-13 | 8.141E-17 | 4.93E-20 | -1.849E-24 |
| 8 | 0.01 | 6.554E-08 | -1.887E-10 | -2.269E-13 | 3.254E-17 | 5.569E-20 | -9.428E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 98.82 | mm | 1.19 | printed | Table VIII |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K is the usual conic constant; D, E, F, G, H and I of the patent belong to r to the power 4, 6, 8,
  10, 12 and 14.
- The printed length from the first surface to the tube (176.02) is 7 mm more than the table adds up
  to. The front plate of the tube is missing in the table.
- Object: the distance of the screen is not printed. It is chosen so that the paraxial image lies on
  the last surface, where the phosphor of the tube is.
- The focal length comes out 0.6 % from the printed one. The indices are for the d line; the tube of
  a television projector is usually green, where they are a little higher.
- The table was read by an AI from the text of the patent and traced before it was taken.
