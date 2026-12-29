# Projection lens for a television tube, 56.397 mm, F/1

- lens: US4682862A/table-5
- source: US4682862A
- example: Table V, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 56.397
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

- Object at a distance of 564.9 from surface 1.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.327 | 7.778 | 1.492 / 57.1 | asphere |
| 2 | 138.425 | 6.197 | air | asphere |
| 3 | -50.009 | 5.556 | 1.492 / 57.1 | asphere |
| 4 | -77.176 | 0.484 | air | asphere |
| 5 | 53.1 | 15.507 | 1.542 / 61.1 |  |
| 6 | -83.602 | 13.899 | air |  |
| 7 | -117.679 | 7.778 | 1.492 / 57.1 | asphere |
| 8 | -54.614 | 20.193 | air | asphere |
| 9 | -30.32 | 6 | 1.527 / 50.0 | glass of the tube or window, asphere |
| 10 | -47.222 | 5 | 1.412 / 50.0 | cooling liquid |
| 11 | -350 | 6 | 1.527 / 50.0 | glass of the tube or window |
| 12 | -350 | 0 | air |  |

Materials are index / Abbe number. 1.491 / 57.2 and 1.492 / 57.1 are acrylic.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -3.072E-06 | -4.5E-09 | -2.493E-12 | 1.564E-15 | 1.921E-18 | -2.267E-22 |
| 2 | 0 | -4.22E-06 | -4.618E-09 | 1.231E-12 | 2.687E-15 | 8.029E-19 | -8.214E-22 |
| 3 | 0 | 4.01E-06 | -7.677E-11 | -5.307E-13 | -4.079E-16 | 8.889E-20 | 3.495E-22 |
| 4 | -1 | 5.604E-06 | 9.357E-10 | -2.048E-12 | -1.806E-15 | -7.616E-20 | 2.017E-21 |
| 7 | 0 | -2.685E-06 | 4.095E-09 | -1.118E-11 | 6.657E-15 | 1.994E-17 | -1.745E-20 |
| 8 | 0.01 | 6.001E-07 | 2.433E-09 | -4.362E-13 | 2.693E-16 | 3.526E-18 | 1.715E-21 |
| 9 | 0 | -6.225E-06 | 9.927E-09 | 1.517E-13 | -6.698E-15 | -2.089E-18 | 2.064E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 56.397 | mm | 0.68 | printed | Table V |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K is the usual conic constant; D, E, F, G, H and I of the patent belong to r to the power 4, 6, 8,
  10, 12 and 14.
- The head of the third column of aspheres says S5. The list of aspheric surfaces has S3 and not S5,
  so the column belongs to surface 3.
- Object: the distance of the screen is not printed. It is chosen so that the paraxial image lies on
  the last surface, where the phosphor of the tube is.
- The focal length agrees with the printed one.
- The outermost 5 % of the full aperture is not well focused on the axis in some of the lenses of
  this patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
