# Small camera lens with one gradient-glass lens, embodiment 27

- lens: US5973850A/embodiment-27
- source: US5973850A
- example: Embodiment 27
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.0
- f_number: 2.8
- half_field_deg: 26.95
- wavelength_um: 0.5876
- reading: AI

## Description

A small lens for a video or phone camera. One of its lenses has a gradient: its index falls from the
axis to the edge and does part of the focusing. From Olympus.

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
- Half field: 26.95 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2 | air | stop |
| 2 | 3.431 | 0.7 | 1.56732/42.83 |  |
| 3 | 2.5037 | 1 | air |  |
| 4 | -1.8741 | 0.9 | 1.83481/42.72 |  |
| 5 | -2.5404 | 0.1 | air |  |
| 6 | 17.9021 | 5.7189 | gradient 1 |  |
| 7 | -5.2222 | 2.596 | air |  |
| 8 | infinity | 0.75 | 1.48749/70.21 |  |
| 9 | infinity | 1.1878 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.7 | -1.0383E-02 | 6.8263E-05 | 4.6667E-06 |
| 1 | 0.4861 | 1.71021 | -1.017E-02 | 6.8263E-05 | 4.7678E-06 |
| 1 | 0.6563 | 1.69562 | -1.0475E-02 | 6.8263E-05 | 4.7678E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4 | mm | 0.05 | printed | heading of embodiment 27 (tolerance: the rounding of the printed value) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
