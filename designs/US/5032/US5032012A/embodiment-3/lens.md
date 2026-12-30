# Telephoto lens with a rear converter of gradient glass, embodiment 3

- lens: US5032012A/embodiment-3
- source: US5032012A
- example: Embodiment 3
- type: converter lens
- elements: 14
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 419.9
- f_number: 4.0
- half_field_deg: 2.95
- wavelength_um: 0.5876
- reading: AI

## Description

A rear converter that goes between a telephoto lens and the camera and makes the focal length
longer. The table has the telephoto lens as well as the converter. At least one lens of the
converter is made of gradient glass, which corrects the field curvature. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.95 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 499.788 | 10.32 | 1.51633/64.15 |  |
| 2 | 1082.166 | 0.51 | air |  |
| 3 | 110.079 | 17.01 | 1.49700/81.61 |  |
| 4 | -988.845 | 0.51 | air |  |
| 5 | 101.16 | 16.29 | 1.43425/95.00 |  |
| 6 | -531.642 | 2.1 | air |  |
| 7 | -419.64 | 6.18 | 1.83400/37.16 |  |
| 8 | 168.18 | 49.497 | air |  |
| 9 | 238.983 | 7.23 | 1.80518/25.43 |  |
| 10 | -142.935 | 3.81 | 1.61340/43.84 |  |
| 11 | 56.85 | 36.642 | air |  |
| 12 | 71.616 | 3.6 | 1.74400/44.73 |  |
| 13 | 38.607 | 9.27 | 1.61700/62.79 |  |
| 14 | 273.27 | 13.413 | air |  |
| 15 | infinity | 9.45 | air | stop |
| 16 | 579.978 | 4.11 | 1.70154/41.24 |  |
| 17 | -218.595 | 2.07 | 1.51742/52.41 |  |
| 18 | 103.818 | 21.12 | air |  |
| 19 | infinity | 2.58 | 1.51633/64.15 |  |
| 20 | infinity | 19.9398 | air |  |
| 21 | -769.5369 | 1.2035 | 1.83481/42.72 |  |
| 22 | 33.0094 | 5.0013 | 1.62004/36.25 |  |
| 23 | -39.2346 | 4.5181 | air |  |
| 24 | -33.53 | 7.1833 | gradient 1 |  |
| 25 | -38.5432 | 38.99512 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.53113 | 1.1216E-03 | -1.7269E-07 | 1.3165E-10 |
| 1 | 0.4861 | 1.53703 | 1.1438E-03 | -1.8678E-07 | 5.4764E-11 |
| 1 | 0.6563 | 1.52852 | 1.1121E-03 | -1.6665E-07 | 1.646E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 419.9 | mm | 1.68 | printed | heading of embodiment 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
