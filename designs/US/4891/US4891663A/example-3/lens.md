# Lithography lens for 248 nm, 1:5, NA 0.3

- lens: US4891663A/example-3
- source: US4891663A
- example: Numerical Example 3, in text.md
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

- Object at a distance of 563.1621 from surface 1.
- Stop: not given in the text. Use surface 12. No expected value depends on it.
- Numerical aperture at the object 0.06.
- Field: image heights up to 9.9.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4168.419 | 8 | SiO2 |  |
| 2 | 200.36 | 6.85 | air |  |
| 3 | 227.621 | 8 | SiO2 |  |
| 4 | 129.791 | 55 | air |  |
| 5 | 202.93 | 24 | SiO2 |  |
| 6 | -203.575 | 1 | air |  |
| 7 | 97.004 | 20 | SiO2 |  |
| 8 | 376.946 | 25 | air |  |
| 9 | 73.952 | 20 | SiO2 |  |
| 10 | 49.693 | 45 | air |  |
| 11 | -68.265 | 12 | SiO2 |  |
| 12 | 324.26 | 40 | air |  |
| 13 | -45.28 | 20 | SiO2 |  |
| 14 | -63.048 | 1 | air |  |
| 15 | -382.898 | 18 | SiO2 |  |
| 16 | -105.801 | 1 | air |  |
| 17 | 380.662 | 16.5 | SiO2 |  |
| 18 | -227.226 | 1 | air |  |
| 19 | 145.429 | 18.5 | SiO2 |  |
| 20 | 1903.56 | 1 | air |  |
| 21 | 87.353 | 20 | SiO2 |  |
| 22 | 106.271 | 76.08496 | air |  |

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
  differences of less than 0.1 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
