# Gradient-glass camera lens, f/2.6, embodiment 7

- lens: US6130787A/embodiment-7
- source: US6130787A
- example: Embodiment 7
- type: camera lens
- elements: 1
- surfaces: sphere
- materials: radial gradient index
- configurations: 1
- object: infinity
- focal_length_mm: 6.248
- f_number: 2.6
- half_field_deg: 12.9
- wavelength_um: 0.5876
- reading: AI

## Description

A single plane-parallel rod of gradient glass that works as a camera lens. The image lies at its
last face, where the image sensor is cemented. From Olympus.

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
- Half field: 12.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 16.4658 | gradient 1 | stop |
| 2 | infinity | 0 | air |  |

Materials are index / Abbe number.

| gradient | wavelength (um) | N0 | N1 |
|---|---|---|---|
| 1 | 0.5876 | 1.6778 | -7.6346E-03 |
| 1 | 0.4861 | 1.691437 | -7.66374E-03 |
| 1 | 0.6563 | 1.672176 | -7.62258E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.248 | mm | 0.024992 | printed | Embodiment 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the index at the d line and Abbe numbers and partial dispersions for N0 and N1.
  The rows for the F line and the C line are calculated from them.
- The table was read by an AI from the text of the patent and traced before it was taken.
