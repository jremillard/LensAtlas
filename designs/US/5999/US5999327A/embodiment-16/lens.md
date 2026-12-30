# Wide-angle objective with a gradient-glass lens, embodiment 16

- lens: US5999327A/embodiment-16
- source: US5999327A
- example: Embodiment 16
- type: endoscope objective
- elements: 2
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.87
- half_field_deg: 65.65
- numerical_aperture: 0.011
- wavelength_um: 0.5876
- reading: AI

## Description

A tiny wide-angle objective for endoscopes and small video cameras. One of its lenses is made of
gradient glass, which corrects the color error of the front lens. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at a distance of 11 from surface 1.
- Stop: 1 behind surface 3, as printed in the patent.
- Numerical aperture at the object 0.011.
- Half field: 65.65 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.36 | 1.88300/40.78 |  |
| 2 | 0.74 | 0.6 | air |  |
| 3 | 1.6 | 5.125 | gradient 1 |  |
| 4 | infinity | 0.02003391 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.7 | -1.258E-01 | 7.8E-03 | -4.7E-04 |
| 1 | 0.4861 | 1.71225 | -1.2609E-01 | 7.9935E-03 | -4.8176E-04 |
| 1 | 0.6563 | 1.69475 | -1.2567E-01 | 7.7985E-03 | -4.7001E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.87 | mm | 0.005 | printed | heading of embodiment 16 (tolerance: the rounding of the printed value) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal length `f` of 0.87 mm does not follow from the table, which gives 0.829 mm. The
  patent also prints the product N20 f^2 as -0.087, which asks for 0.832 mm. So the 0.87 is probably
  a misprint of 0.83. It is kept as printed.
- Embodiments 16 and 17 have the same gradient glass.
- Stop: the text puts it inside the gradient lens, 1 mm behind its front surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
