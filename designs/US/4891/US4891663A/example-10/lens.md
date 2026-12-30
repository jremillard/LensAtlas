# Lithography lens for 248 nm, 1:10, NA 0.35

- lens: US4891663A/example-10
- source: US4891663A
- example: Numerical Example 10, in text.md
- type: lithography, lenses
- elements: 11
- surfaces: sphere
- materials: fused silica, one index
- configurations: 1
- object: finite
- magnification: -0.1
- numerical_aperture: 0.35
- wavelength_um: 0.2485
- reading: AI

## Description

A lens for wafer steppers with a KrF laser of 248.5 nm, by Canon, from the patent "Projection
exposure apparatus". It makes the picture of the mask 10 times smaller on the wafer. All 11 lenses
are of fused silica and have spherical surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material is fused silica. Its index is 1.521130 at 248.5 nm, the only wavelength of the
  patent.

## System

- Object at a distance of 628.0156 from surface 1.
- Stop: not given in the text. Use surface 13. No expected value depends on it.
- Numerical aperture at the object 0.035.
- Field: image heights up to 7.07.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 422.756 | 8 | SiO2 |  |
| 2 | 150.109 | 6.85 | air |  |
| 3 | 1880.246 | 8 | SiO2 |  |
| 4 | 191.73 | 20 | air |  |
| 5 | 201.773 | 24 | SiO2 |  |
| 6 | -198.369 | 1 | air |  |
| 7 | 221.404 | 20 | SiO2 |  |
| 8 | 14386.6 | 85 | air |  |
| 9 | 62.746 | 20 | SiO2 |  |
| 10 | 43.854 | 55 | air |  |
| 11 | -123.923 | 12 | SiO2 |  |
| 12 | 90.04 | 30 | air |  |
| 13 | -36.999 | 20 | SiO2 |  |
| 14 | -49.482 | 27.5 | air |  |
| 15 | -519.716 | 18 | SiO2 |  |
| 16 | -110.023 | 1 | air |  |
| 17 | 311.39 | 16.5 | SiO2 |  |
| 18 | -265.186 | 1 | air |  |
| 19 | 121.675 | 18.5 | SiO2 |  |
| 20 | 746.328 | 1 | air |  |
| 21 | 68.124 | 20 | SiO2 |  |
| 22 | 122.498 | 72.06527 | air |  |

SiO2 is fused silica with the index 1.521130 at 248.5 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, with sign |  | -0.1 |  | 0.0004 | printed | text before the examples |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the opening that sets the beam does not have to be a real one and gives
  no place in the table. With the stop at surface 13, inside the second lens group as drawn, the
  middle rays reach the image nearly straight, so that is the best guess.
- Object: its distance is not printed. It is calculated from the printed magnification.
- The patent prints 13.00 for the thickness of surface 15, here and in the family patent US4977426A.
  That is a misprint of 18.00: example 7, which is almost the same lens, has 18.00, and with it the
  light on the axis meets in one point (path difference 0.8 wavelengths instead of 10).
- Field: the patent prints a picture area of 10 x 10 mm. Half of its diagonal is given above.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.8 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
