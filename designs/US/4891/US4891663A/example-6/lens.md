# Lithography lens for 248 nm, 1:10, NA 0.35

- lens: US4891663A/example-6
- source: US4891663A
- example: Numerical Example 6, in text.md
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

- Object at a distance of 599.9915 from surface 1.
- Stop: not given in the text. Use surface 12. No expected value depends on it.
- Numerical aperture at the object 0.035.
- Field: image heights up to 7.07.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 419.004 | 8 | SiO2 |  |
| 2 | 121.565 | 6.85 | air |  |
| 3 | 575.567 | 8 | SiO2 |  |
| 4 | 130.691 | 60 | air |  |
| 5 | 243.521 | 24 | SiO2 |  |
| 6 | -189.899 | 1 | air |  |
| 7 | 178.626 | 20 | SiO2 |  |
| 8 | -587.514 | 30 | air |  |
| 9 | 70.167 | 20 | SiO2 |  |
| 10 | 49.06 | 55 | air |  |
| 11 | -80.629 | 12 | SiO2 |  |
| 12 | 162.193 | 30 | air |  |
| 13 | -38.345 | 20 | SiO2 |  |
| 14 | -53.859 | 1 | air |  |
| 15 | -486.676 | 18 | SiO2 |  |
| 16 | -88.984 | 1 | air |  |
| 17 | 282.794 | 16.5 | SiO2 |  |
| 18 | -231.051 | 1 | air |  |
| 19 | 120.605 | 18.5 | SiO2 |  |
| 20 | 572.79 | 1 | air |  |
| 21 | 68.11 | 20 | SiO2 |  |
| 22 | 103.072 | 64.11736 | air |  |

SiO2 is fused silica with the index 1.521130 at 248.5 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, with sign |  | -0.1 |  | 0.0004 | printed | text before the examples |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the opening that sets the beam does not have to be a real one and gives
  no place in the table. With the stop at surface 12, inside the second lens group as drawn, the
  middle rays reach the image nearly straight, so that is the best guess.
- Object: its distance is not printed. It is calculated from the printed magnification.
- Field: the patent prints a picture area of 10 x 10 mm. Half of its diagonal is given above.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.2 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
