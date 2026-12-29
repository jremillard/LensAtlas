# Projection lens for a television tube, 65.714 mm, F/1

- lens: US4682862A/table-4
- source: US4682862A
- example: Table IV, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 65.714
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

- Object at a distance of 913.11 from surface 1.
- Stop: 4 behind surface 5, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.923 | 7 | 1.492 / 57.1 | asphere |
| 2 | 149.223 | 11.287 | air | asphere |
| 3 | -48.366 | 6 | 1.492 / 57.1 | asphere |
| 4 | -54.421 | 0.63 | air | asphere |
| 5 | 56.452 | 20 | 1.517 / 64.2 |  |
| 6 | -122.416 | 20.4 | air |  |
| 7 | -528.353 | 7 | 1.492 / 57.1 | asphere |
| 8 | -92.237 | 18.69 | air | asphere |
| 9 | -34.045 | 4 | 1.517 / 64.2 |  |
| 10 | -42.5 | 1.94 | 1.412 / 50.0 | cooling liquid |
| 11 | infinity | 12.7 | 1.527 / 50.0 | glass of the tube or window |
| 12 | -500 | 0 | air | asphere |

Materials are index / Abbe number. 1.491 / 57.2 and 1.492 / 57.1 are acrylic.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.094E-06 | -1.601E-09 | -4.057E-13 | 6.501E-16 | 5.94E-19 | -2.167E-22 |
| 2 | 0 | -1.809E-06 | -1.532E-09 | 5.851E-13 | 1.435E-15 | -1.322E-18 | 7.946E-22 |
| 3 | 0 | 1.837E-06 | 5.452E-10 | 1.441E-13 | -3.674E-16 | 1.885E-19 | -5.718E-23 |
| 4 | -1 | 1.295E-06 | 3.826E-10 | -3.176E-13 | -2.475E-16 | 2.419E-19 | -1.029E-22 |
| 7 | 0 | -5.413E-07 | -2.915E-09 | -1.622E-12 | -2.339E-16 | 2.514E-18 | -6.678E-23 |
| 8 | 0.01 | 8.753E-07 | -6.176E-10 | -3.377E-12 | 1.62E-15 | -2.098E-20 | 1.452E-21 |
| 12 | 0 | -1.233E-06 | 5.939E-10 | -9.726E-14 | 4.616E-18 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 65.714 | mm | 0.79 | printed | Table IV |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K is the usual conic constant; D, E, F, G, H and I of the patent belong to r to the power 4, 6, 8,
  10, 12 and 14.
- Surface 2: the patent prints F = -0.5851E-12. With it the light on the axis does not come together
  (path differences over 300 wavelengths), with the plus sign it does (6), and the lenses of Tables
  V to VII have a plus there too. So the sign is a misprint.
- Object: the distance of the screen is not printed. It is chosen so that the paraxial image lies on
  the last surface, where the phosphor of the tube is.
- The focal length comes out 0.5 % from the printed one. The indices are for the d line; the tube of
  a television projector is usually green, where they are a little higher.
- The table was read by an AI from the text of the patent and traced before it was taken.
