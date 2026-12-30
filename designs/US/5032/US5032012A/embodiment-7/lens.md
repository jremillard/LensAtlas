# Telephoto lens with a rear converter of gradient glass, embodiment 7

- lens: US5032012A/embodiment-7
- source: US5032012A
- example: Embodiment 7
- type: converter lens
- elements: 5
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 68.5
- f_number: 7.4
- half_field_deg: 17.5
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
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.5 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.3582 | 4.2851 | 1.73400/51.49 |  |
| 2 | 26.3877 | 0.6518 | air |  |
| 3 | -36.6775 | 0.8023 | 1.68893/31.08 |  |
| 4 | 11.0858 | 1.4045 | air |  |
| 5 | 39.2241 | 1.5043 | 1.79952/42.24 |  |
| 6 | -22.3834 | 0.8023 | air |  |
| 7 | infinity | 1.0465 | air | stop |
| 8 | -21.2864 | 1.5001 | gradient 1 |  |
| 9 | -12.6778 | 3.2653 | air |  |
| 10 | -10.0587 | 2.0005 | gradient 2 |  |
| 11 | -11.0809 | 42.6208 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.62364 | 2.0928E-03 | 1.2598E-05 | 9.1533E-08 |
| 1 | 0.4861 | 1.63068 | 2.1699E-03 | 1.2554E-05 | 9.1319E-08 |
| 1 | 0.6563 | 1.62062 | 2.0598E-03 | 1.2617E-05 | 9.1625E-08 |
| 2 | 0.5876 | 1.62364 | 8.9354E-03 | 3.6528E-05 | 1.7731E-07 |
| 2 | 0.4861 | 1.63611 | 8.9667E-03 | 3.6812E-05 | 1.7793E-07 |
| 2 | 0.6563 | 1.61829 | 8.922E-03 | 3.6406E-05 | 1.7704E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 68.5 | mm | 0.274 | printed | heading of embodiment 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
