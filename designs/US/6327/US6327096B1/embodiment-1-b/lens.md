# Camera lens made of a single gradient rod, 5.4 mm, f/2

- lens: US6327096B1/embodiment-1-b
- source: US6327096B1
- example: Embodiment 1-B in text.md
- type: camera lens
- elements: 1
- surfaces: sphere
- materials: radial gradient index
- configurations: 1
- object: infinity
- focal_length_mm: 5.38
- f_number: 2.0
- half_field_deg: 17.25
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a video camera by Olympus. It is nothing but a rod with flat faces whose refractive index
falls from the axis to the rim. The sensor touches the rear face of the rod.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 14.0632 | gradient 1 |  |
| 2 | infinity | 0 | air | rear face of the rod, touches the image |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.664 | -1.038E-02 | 1E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.38 | mm | 0.015 | printed | Embodiment 1-B |
| image | paraxial image distance behind the last surface |  | 0 | mm | 0.01 | printed | Embodiment 1-B, f_B = 0 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The gradient rod is a piece of a rod that the patent uses in several lenses at once; only its
  length is different.
- The dispersion of the gradient is given in the patent by the constants V_0 = 38.2 (Abbe number on
  the axis) and V_1 = V_2 = 300. The table here has the d line only.
- The image lies on the rear face of the rod by calculation as well, within 0.001 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
