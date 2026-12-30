# Camera lens with gradient glass and an ordinary lens against its color error, embodiment 12

- lens: US5995295A/embodiment-12
- source: US5995295A
- example: Embodiment 12
- type: camera lens
- elements: 2
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.38
- f_number: 1.95
- half_field_deg: 20.3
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
- Stop: 5 behind surface 3, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.3 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.2145 | 7.1453 | 1.48749/70.21 |  |
| 2 | 6.6013 | 0.4 | air |  |
| 3 | infinity | 19.7061 | gradient 1 |  |
| 4 | infinity | 0.05874862 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.6 | -8.866E-03 | 9.0122E-06 |
| 1 | 0.4861 | 1.60933 | -8.8934E-03 | 9.0122E-06 |
| 1 | 0.6563 | 1.596 | -8.8542E-03 | 9.0122E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.38 | mm | 0.0175 | printed | heading of embodiment 12 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts it inside the gradient lens, 5 mm behind its front surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
