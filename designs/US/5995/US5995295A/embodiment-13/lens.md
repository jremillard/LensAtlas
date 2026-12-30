# Camera lens with gradient glass and an ordinary lens against its color error, embodiment 13

- lens: US5995295A/embodiment-13
- source: US5995295A
- example: Embodiment 13
- type: camera lens
- elements: 2
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.84
- f_number: 1.21
- half_field_deg: 32.45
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
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.45 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.1476 | 2.8898 | 1.72342 |  |
| 2 | infinity | 0 | air |  |
| 3 | infinity | 14.7528 | gradient 1 |  |
| 4 | infinity | 0.06846816 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.65 | -1.3746E-02 | -1.3709E-05 | 4.1168E-06 |
| 1 | 0.4861 | 1.65758 | -1.3743E-02 | -1.3709E-05 | 4.1168E-06 |
| 1 | 0.6563 | 1.64675 | -1.3747E-02 | -1.3709E-05 | 4.1168E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.84 | mm | 0.0154 | printed | heading of embodiment 13 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
