# Small camera lens with one gradient-glass lens, embodiment 44

- lens: US5973850A/embodiment-44
- source: US5973850A
- example: Embodiment 44
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.61
- f_number: 2.8
- half_field_deg: 29.0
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
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.0 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.4861 | 0.8 | 1.77250/49.60 |  |
| 2 | -3.351 | 0.15 | air |  |
| 3 | 58.9888 | 0.7 | 1.88300/40.78 |  |
| 4 | -9.9727 | 0.4195 | air |  |
| 5 | infinity | 0.4 | air | stop |
| 6 | -2.0492 | 8.7675 | gradient 1 |  |
| 7 | infinity | 0.75 | 1.48749/70.21 |  |
| 8 | infinity | 1.1918 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.6 | -2.5898E-02 | 2.499E-04 | 1.5312E-05 |
| 1 | 0.4861 | 1.6084 | -2.5981E-02 | 2.499E-04 | 1.5312E-05 |
| 1 | 0.6563 | 1.5964 | -2.5862E-02 | 2.499E-04 | 1.5312E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.61 | mm | 0.0144 | printed | heading of embodiment 44 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
