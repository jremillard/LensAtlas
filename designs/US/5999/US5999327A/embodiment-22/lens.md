# Wide-angle objective with a gradient-glass lens, embodiment 22

- lens: US5999327A/embodiment-22
- source: US5999327A
- example: Embodiment 22
- type: endoscope objective
- elements: 3
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.96
- f_number: 4.25
- half_field_deg: 56.45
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

- Object at infinity.
- Stop: 0.9471 behind surface 3, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 56.45 degrees.
- Wavelengths: 0.4358, 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.51633/64.15 |  |
| 2 | infinity | 0.15 | air |  |
| 3 | -1.7433 | 2.3691 | gradient 1 |  |
| 4 | -0.9326 | 0.38 | air |  |
| 5 | infinity | 0.75 | 1.53172/48.91 |  |
| 6 | infinity | -0.09256578 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.57 | -1.8143E-01 | 9.8792E-02 | -1.8066E-01 |
| 1 | 0.4358 | 1.58176 | -1.8795E-01 | 1.0115E-01 | -1.8621E-01 |
| 1 | 0.4861 | 1.57665 | -1.8517E-01 | 1.0083E-01 | -1.8438E-01 |
| 1 | 0.6563 | 1.56715 | -1.7983E-01 | 9.792E-02 | -1.7907E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.96 | mm | 0.005 | printed | heading of embodiment 22 (tolerance: the rounding of the printed value) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts it inside the gradient lens, 0.9471 mm behind its front surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
