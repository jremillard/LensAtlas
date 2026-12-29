# Projection lens for a television tube, 77.89 mm, F/1

- lens: US4776681A/table-11
- source: US4776681A
- example: Table XI, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 77.89
- f_number: 1.0
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens for projection television, by U.S. Precision Lens. It throws the picture of a
bright one-color tube on a screen. A weak front lens with aspheres corrects the errors of the wide
beam, a strong double convex lens does the work, and a negative lens at the tube flattens the field.
The table runs from the screen to the tube. A weak bent lens between the strong one and the tube
corrects the light far from the axis.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1263 from surface 1.
- Stop: 36.78 behind surface 2, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 276.954 | 8 | 1.492 / 57.1 | asphere |
| 2 | -713.989 | 39.544 | air | asphere |
| 3 | 64.059 | 21 | 1.527 / 56.0 |  |
| 4 | -345.419 | 8.542 | air |  |
| 5 | 281.339 | 9 | 1.492 / 57.1 | asphere |
| 6 | -243.16 | 41.801 | air | asphere |
| 7 | -38.694 | 5 | 1.586 / 34.0 | asphere |
| 8 | -46 | 7 | 1.460 / 50.0 | cooling liquid |
| 9 | infinity | 0 | air |  |

Materials are index / Abbe number. 1.491 / 57.2 and 1.492 / 57.1 are acrylic.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.863E-06 | -2.21E-10 | 3.575E-13 | -2.164E-16 | 1.158E-19 | -2.149E-23 |
| 2 | 0 | -1.562E-06 | 3.054E-10 | -1.572E-13 | 1.507E-16 | -3.256E-20 | 3.603E-24 |
| 5 | -1 | 9.945E-07 | 8.919E-10 | 2.028E-13 | 5.708E-17 | 1.91E-20 | 1.193E-24 |
| 6 | -1 | 1.66E-06 | 1.445E-09 | 7.721E-14 | 7.461E-17 | 1.131E-19 | 5.59E-23 |
| 7 | 0.01 | -5.606E-06 | 9.556E-09 | -9.504E-12 | 6.372E-15 | -2.957E-18 | 8.632E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 77.89 | mm | 1.09 | printed | Table XI |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K is the usual conic constant; D, E, F, G, H and I of the patent belong to r to the power 4, 6, 8,
  10, 12 and 14.
- The patent prints 560.0 for the Abbe number of the second lens. 56.0 is taken. For surface 2 it
  prints I = 0.3603E-22. With this the light at the edge misses the focus by 13 mm, with 0.3603E-23
  all of it comes together (2 wavelengths). So the exponent is a misprint.
- Object: the distance of the screen is not printed. It is chosen so that the paraxial image lies on
  the last surface, where the phosphor of the tube is.
- The focal length comes out 0.4 % from the printed one. The indices are for the d line; the tube of
  a television projector is usually green, where they are a little higher.
- The table was read by an AI from the text of the patent and traced before it was taken.
