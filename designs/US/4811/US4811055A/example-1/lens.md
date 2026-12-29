# Lithography lens for 248.5 nm, 1:1, F/3

- lens: US4811055A/example-1
- source: US4811055A
- example: Example I, in text.md
- type: lithography, lenses
- elements: 13
- surfaces: sphere
- materials: fused silica and calcium fluoride, index at four wavelengths
- configurations: 1
- object: finite
- magnification: -1
- numerical_aperture: 0.167
- wavelength_um: 0.2485
- reading: AI

## Description

A symmetric lens that copies the pattern of a mask onto a wafer at the same size, by Canon, from the
patent "Projection exposure apparatus". It is made for a KrF laser near 248.5 nm. The laser is tuned
by a few nm to change the magnification a little. The 12 lenses are of fused silica and calcium
fluoride and have spherical surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The materials are fused silica and calcium fluoride. The table below has their indices at four
  wavelengths.

## System

- Object at a distance of 88.7406 from surface 1.
- Stop: not given. Use surface 12. No expected value depends on it.
- Numerical aperture at the object 0.1667.
- Field: image heights up to 14.14.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1182.83 | 13 | SiO2 |  |
| 2 | 109.68 | 15.75 | air |  |
| 3 | 166.81 | 23.5 | SiO2 |  |
| 4 | -102.87 | 0.2 | air |  |
| 5 | 154.17 | 14 | CaF2 |  |
| 6 | -356.76 | 1.06 | air |  |
| 7 | 98.47 | 14.5 | CaF2 |  |
| 8 | 322.65 | 1.94 | air |  |
| 9 | 61.05 | 21.5 | CaF2 |  |
| 10 | 393.58 | 15 | SiO2 |  |
| 11 | 32.58 | 17.06 | air |  |
| 12 | -150.94 | 25.02 | SiO2 |  |
| 13 | 150.94 | 17.06 | air |  |
| 14 | -32.58 | 15 | SiO2 |  |
| 15 | -393.58 | 21.5 | CaF2 |  |
| 16 | -61.05 | 1.94 | air |  |
| 17 | -322.65 | 14.5 | CaF2 |  |
| 18 | -98.47 | 1.06 | air |  |
| 19 | 356.76 | 14 | CaF2 |  |
| 20 | -154.17 | 0.2 | air |  |
| 21 | 102.87 | 23.5 | SiO2 |  |
| 22 | -166.81 | 15.75 | air |  |
| 23 | -109.68 | 13 | SiO2 |  |
| 24 | -1182.83 | 88.74054 | air |  |

SiO2: 1.52113 at 248.5 nm, 1.51997 at 249.5 nm, 1.52173 at 248 nm, 1.51775 at 251.5 nm. CaF2:
1.46334, 1.46314, 1.46344 and 1.46273 at the same wavelengths. At the d line the indices are 1.45867
and 1.43387, the Abbe numbers 67.9 and 95.1.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, with sign |  | -1 |  | 0.004 | printed | text behind the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: its distance is not printed. It is calculated from the printed magnification.
- Aperture: the patent prints an effective F-number of 3.0 at the magnification of 1. That is a
  numerical aperture of 1/6.
- Field: the patent prints an image field of 20 mm x 20 mm. Half of its diagonal is 14.14 mm.
- Stop: the lens is symmetric around the middle of the lens between surfaces 12 and 13.
- Example II of the patent has the same table and is used in another arrangement of the machine.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.2 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
