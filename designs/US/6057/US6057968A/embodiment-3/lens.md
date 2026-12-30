# Microscope eyepiece with a gradient-glass lens, embodiment 3

- lens: US6057968A/embodiment-3
- source: US6057968A
- example: Embodiment 3
- type: eyepiece
- elements: 3
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25.0
- f_number: 12.5
- wavelength_um: 0.5876
- reading: AI

## Description

A 10x eyepiece with a field number of 20. One lens is made of gradient glass, so that few lenses are
enough. The table runs from the eye. From Olympus.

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
- Field: image heights up to 10.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 20 | air | stop |
| 2 | infinity | 10 | gradient 1 |  |
| 3 | -25.3473 | 1.34 | air |  |
| 4 | 130.5629 | 6.89 | 1.72342/37.95 |  |
| 5 | -38.7464 | 2 | air |  |
| 6 | 41.8416 | 5.78 | 1.80518/25.43 |  |
| 7 | 30.1216 | 15.33735 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.5 | 1.984E-05 | 1.1087E-06 | 2.3745E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25 | mm | 0.1 | printed | heading of embodiment 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the dispersion of the gradient glass only as V00 and V10, so the coefficients are
  known for the d line only.
- The table runs from the eye to the field stop, as in the patent. Surface 1 is the eye point.
- Field: the field number 20 is printed. It is the diameter of the field stop, where the image of
  this table lies.
- The table was read by an AI from the text of the patent and traced before it was taken.
