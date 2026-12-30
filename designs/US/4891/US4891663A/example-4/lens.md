# Lithography lens for 248 nm, 1:5, NA 0.3

- lens: US4891663A/example-4
- source: US4891663A
- example: Numerical Example 4, in text.md
- type: lithography, lenses
- elements: 12
- surfaces: sphere
- materials: fused silica, one index
- configurations: 1
- object: finite
- magnification: -0.2
- numerical_aperture: 0.3
- wavelength_um: 0.2485
- reading: AI

## Description

A lens for wafer steppers with a KrF laser of 248.5 nm, by Canon, from the patent "Projection
exposure apparatus". It makes the picture of the mask 5 times smaller on the wafer. All 12 lenses
are of fused silica and have spherical surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material is fused silica. Its index is 1.521130 at 248.5 nm, the only wavelength of the
  patent.

## System

- Object at a distance of 437.9825 from surface 1.
- Stop: not given in the text. Use surface 13. No expected value depends on it.
- Numerical aperture at the object 0.06.
- Field: image heights up to 9.9.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -856.71 | 8 | SiO2 |  |
| 2 | 195.588 | 6.82 | air |  |
| 3 | 256.89 | 8 | SiO2 |  |
| 4 | 100.855 | 75.5 | air |  |
| 5 | 229.819 | 24 | SiO2 |  |
| 6 | -156.275 | 1 | air |  |
| 7 | 111.478 | 15 | SiO2 |  |
| 8 | 300.96 | 2.75 | air |  |
| 9 | 195.798 | 17 | SiO2 |  |
| 10 | 451.07 | 3.35 | air |  |
| 11 | 95.355 | 42 | SiO2 |  |
| 12 | 44.98 | 15 | air |  |
| 13 | -118.441 | 12 | SiO2 |  |
| 14 | -173.706 | 22 | air |  |
| 15 | -43.484 | 40 | SiO2 |  |
| 16 | -81.052 | 4 | air |  |
| 17 | -9783 | 18 | SiO2 |  |
| 18 | -117.93 | 1.95 | air |  |
| 19 | 423.48 | 16.5 | SiO2 |  |
| 20 | -270.027 | 2 | air |  |
| 21 | 170.348 | 18.5 | SiO2 |  |
| 22 | 329.598 | 25 | air |  |
| 23 | 81.424 | 20 | SiO2 |  |
| 24 | 107.27 | 35.47695 | air |  |

SiO2 is fused silica with the index 1.521130 at 248.5 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, with sign |  | -0.2 |  | 0.0008 | printed | text before the examples |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the opening that sets the beam does not have to be a real one and gives
  no place in the table. With the stop at surface 13, inside the second lens group as drawn, the
  middle rays reach the image nearly straight, so that is the best guess.
- Object: its distance is not printed. It is calculated from the printed magnification.
- Field: the patent prints a picture area of 14 x 14 mm. Half of its diagonal is given above.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of less than 0.1 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
