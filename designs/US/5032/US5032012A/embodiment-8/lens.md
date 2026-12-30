# Telephoto lens with a rear converter of gradient glass, embodiment 8

- lens: US5032012A/embodiment-8
- source: US5032012A
- example: Embodiment 8
- type: converter lens
- elements: 5
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 57.6
- f_number: 6.2
- half_field_deg: 20.55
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
- Half field: 20.55 degrees.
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
| 7 | infinity | 1.1485 | air | stop |
| 8 | -15.9198 | 1.3135 | 1.48749/70.20 |  |
| 9 | -11.1966 | 3.2654 | air |  |
| 10 | -10.4908 | 1.8346 | gradient 1 |  |
| 11 | -11.0866 | 35.54973 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.62364 | 8.9131E-03 | 3.6662E-05 | 1.8429E-07 |
| 1 | 0.4861 | 1.63611 | 9.0049E-03 | 3.5379E-05 | 1.8472E-07 |
| 1 | 0.6563 | 1.61829 | 8.8738E-03 | 3.7212E-05 | 1.8411E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 57.6 | mm | 0.23 | printed | heading of embodiment 8 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
