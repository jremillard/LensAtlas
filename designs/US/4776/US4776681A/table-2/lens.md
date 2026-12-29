# Projection lens for a television tube, 98 mm, F/1

- lens: US4776681A/table-2
- source: US4776681A
- example: Table II, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 98.0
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

- Object at a distance of 2636.9 from surface 1.
- Stop: 32.8 behind surface 2, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 101.387 | 12.64 | 1.492 / 57.1 | asphere |
| 2 | 176.364 | 35.27 | air | asphere |
| 3 | 92.755 | 23.6 | 1.589 / 61.3 |  |
| 4 | -182.539 | 30.11 | air |  |
| 5 | 669.24 | 10.6 | 1.492 / 57.1 | asphere |
| 6 | 1279.583 | 33.232 | air | asphere |
| 7 | -46.976 | 6 | 1.492 / 57.1 | asphere |
| 8 | -72 | 5 | 1.439 / 55.0 | cooling liquid |
| 9 | infinity | 0 | air |  |

Materials are index / Abbe number. 1.491 / 57.2 and 1.492 / 57.1 are acrylic.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -8.415E-07 | -3.459E-10 | -1.754E-14 | 9.931E-18 | 2.677E-21 | 8.838E-26 |
| 2 | 0 | -6.444E-07 | -2.767E-10 | -1.466E-14 | 2.113E-17 | 1.639E-21 | -3.375E-25 |
| 5 | 0 | -6.034E-07 | -5.18E-10 | -1.675E-13 | 1.545E-16 | 4.823E-20 | -2.839E-23 |
| 6 | 0 | -1.786E-08 | -3.985E-10 | -8.618E-14 | 7.902E-17 | 4.447E-20 | -1.152E-23 |
| 7 | -0.2 | -8.718E-07 | 5.821E-10 | -9.587E-14 | -7.466E-17 | 8.381E-22 | 2.365E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 98 | mm | 1.37 | printed | Table II |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K is the usual conic constant; D, E, F, G, H and I of the patent belong to r to the power 4, 6, 8,
  10, 12 and 14.
- The patent prints E = -0.5180E-0 for surface 5; the other surfaces have values near 1E-9, so
  -0.5180E-09 is taken. For surface 2 it prints H = 0.1639E-12. That is impossible for a lens of
  this size. With 0.1639E-20 the light on the axis comes together, with 0.1639E-19 it does not.
- Object: the distance of the screen is not printed. It is chosen so that the paraxial image lies on
  the last surface, where the phosphor of the tube is.
- The focal length comes out 1.4 % from the printed one. The indices are for the d line; the tube of
  a television projector is usually green, where they are a little higher.
- The table was read by an AI from the text of the patent and traced before it was taken.
