# Camera lens with gradient glass and an ordinary lens against its color error, embodiment 15

- lens: US5995295A/embodiment-15
- source: US5995295A
- example: Embodiment 15
- type: camera lens
- elements: 2
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.0
- f_number: 2.0
- half_field_deg: 22.4
- wavelength_um: 0.5876
- reading: AI

## Description

A small camera lens of only two elements. The gradient glass does most of the focusing, and a lens
of ordinary glass corrects its color error. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: 3.8973 behind surface 3, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.4 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.3948 | 1 | 1.74100/52.65 |  |
| 2 | 7.5833 | 0.3 | air |  |
| 3 | infinity | 23.7362 | gradient 1 |  |
| 4 | infinity | 0.1999498 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.7 | -8E-03 | 6.343E-06 |
| 1 | 0.4861 | 1.71089 | -8.0204E-03 | 6.343E-06 |
| 1 | 0.6563 | 1.69533 | -7.9912E-03 | 6.343E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4 | mm | 0.016 | printed | heading of embodiment 15 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts it inside the gradient lens, 3.8973 mm behind its front surface.
- The table is for an object at infinity. For an object at 100 mm the text prints a space of
  0.6148 instead of 0.3 between the lenses, which keeps the image in place (calculated).
- The table was read by an AI from the text of the patent and traced before it was taken.
