# Lithography lens for 248 nm, 1:5, NA 0.3

- lens: US4891663A/example-1
- source: US4891663A
- example: Numerical Example 1, in text.md
- type: lithography, lenses
- elements: 11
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
exposure apparatus". It makes the picture of the mask 5 times smaller on the wafer. All 11 lenses
are of fused silica and have spherical surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material is fused silica. Its index is 1.521130 at 248.5 nm, the only wavelength of the
  patent.

## System

- Object at a distance of 593.9491 from surface 1.
- Stop: not given in the text. Use surface 12. No expected value depends on it.
- Numerical aperture at the object 0.06.
- Field: image heights up to 9.9.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2000.527 | 8 | SiO2 |  |
| 2 | 215.968 | 6.85 | air |  |
| 3 | 211.06 | 8 | SiO2 |  |
| 4 | 128.641 | 60 | air |  |
| 5 | 195.942 | 24 | SiO2 |  |
| 6 | -218.473 | 1 | air |  |
| 7 | 99.751 | 20 | SiO2 |  |
| 8 | 388.304 | 30 | air |  |
| 9 | 76.621 | 20 | SiO2 |  |
| 10 | 50.484 | 40 | air |  |
| 11 | -67.422 | 12 | SiO2 |  |
| 12 | 292.877 | 60 | air |  |
| 13 | -48.915 | 20 | SiO2 |  |
| 14 | -67.129 | 1 | air |  |
| 15 | -387.231 | 18 | SiO2 |  |
| 16 | -117.983 | 1 | air |  |
| 17 | 307.379 | 16.5 | SiO2 |  |
| 18 | -238.794 | 1 | air |  |
| 19 | 139.999 | 18.5 | SiO2 |  |
| 20 | 1444.435 | 1 | air |  |
| 21 | 86.822 | 20 | SiO2 |  |
| 22 | 102.183 | 75.43394 | air |  |

SiO2 is fused silica with the index 1.521130 at 248.5 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, with sign |  | -0.2 |  | 0.0008 | printed | text before the examples |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the opening that sets the beam does not have to be a real one and gives
  no place in the table. With the stop at surface 12, inside the second lens group as drawn, the
  middle rays reach the image nearly straight, so that is the best guess.
- Object: its distance is not printed. It is calculated from the printed magnification.
- Field: the patent prints a picture area of 14 x 14 mm. Half of its diagonal is given above.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.1 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
