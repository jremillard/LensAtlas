# Zoom lens with one gradient-glass lens as the main group, embodiment 5

- lens: US6163411A/embodiment-5
- source: US6163411A
- example: Embodiment 5
- type: zoom lens
- elements: 1
- surfaces: sphere
- materials: radial gradient index
- configurations: 1
- object: infinity
- focal_length_mm: 1.92
- f_number: 2.0
- half_field_deg: 24.5
- wavelength_um: 0.5876
- reading: AI

## Description

A small zoom lens. A single thick lens of gradient glass does the work of the whole imaging group.
From Olympus.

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
- Half field: 24.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 5.12 | gradient 1 | stop |
| 2 | infinity | 9.97624e-05 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 |
|---|---|---|---|
| 1 | 0.5876 | 1.7 | -8E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.92 | mm | 0.00768 | printed | heading of embodiment 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the dispersion of the gradient glass only as V0 and V1 (index change divided by
  the difference between the F and C lines), so the coefficients are listed for the d line only. V0
  = 40, V1 = 655.
- The table was read by an AI from the text of the patent and traced before it was taken.
