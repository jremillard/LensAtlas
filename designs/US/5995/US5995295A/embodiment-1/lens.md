# Camera lens with gradient glass and an ordinary lens against its color error, embodiment 1

- lens: US5995295A/embodiment-1
- source: US5995295A
- example: Embodiment 1
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.2
- f_number: 2.0
- half_field_deg: 21.0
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
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.0 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.4898 | 1 | 1.48749/70.21 |  |
| 2 | infinity | 8 | gradient 1 |  |
| 3 | infinity | 1 | 1.51633/64.15 |  |
| 4 | infinity | 1.570401 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.75 | -1.9934E-02 | -2.8601E-05 |
| 1 | 0.4861 | 1.76167 | -2.0005E-02 | -2.8703E-05 |
| 1 | 0.6563 | 1.745 | -1.9904E-02 | -2.8557E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.2 | mm | 0.05 | printed | heading of embodiment 1 (tolerance: the rounding of the printed value) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts it between the first lens and the gradient lens, which touch. Embodiment 8,
  the same lens, prints it there in its table.
- The table was read by an AI from the text of the patent and traced before it was taken.
