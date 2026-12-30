# Telephoto lens with a rear converter of gradient glass, embodiment 6

- lens: US5032012A/embodiment-6
- source: US5032012A
- example: Embodiment 6
- type: converter lens
- elements: 5
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 68.2
- f_number: 7.3
- half_field_deg: 17.55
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
- Half field: 17.55 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.3851 | 4.2962 | 1.73400/51.49 |  |
| 2 | 26.4561 | 0.6535 | air |  |
| 3 | -36.7727 | 0.8044 | 1.68893/31.08 |  |
| 4 | 11.1146 | 1.4081 | air |  |
| 5 | 39.3259 | 1.5082 | 1.79952/42.24 |  |
| 6 | -22.4415 | 0.75 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | -49.6685 | 2.115 | gradient 1 |  |
| 9 | -14.7979 | 2.7775 | air |  |
| 10 | -8.3704 | 2.6573 | gradient 2 |  |
| 11 | -11.6991 | 43.43135 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.68526 | 3.657E-03 | 1.3247E-05 | -2.5939E-07 |
| 1 | 0.4861 | 1.69383 | 3.7139E-03 | 1.3015E-05 | -2.5903E-07 |
| 1 | 0.6563 | 1.68159 | 3.6326E-03 | 1.3346E-05 | -2.5955E-07 |
| 2 | 0.5876 | 1.65 | 4.3621E-03 | 7.3007E-06 | 4.9114E-08 |
| 2 | 0.4861 | 1.66338 | 4.3689E-03 | 7.471E-06 | 4.9973E-08 |
| 2 | 0.6563 | 1.64426 | 4.3592E-03 | 7.2277E-06 | 4.8746E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 68.2 | mm | 0.273 | printed | heading of embodiment 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
