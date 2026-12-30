# Small camera lens with one gradient-glass lens, embodiment 12

- lens: US5973850A/embodiment-12
- source: US5973850A
- example: Embodiment 12
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.59
- f_number: 2.8
- half_field_deg: 37.9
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
- Half field: 37.9 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.9859 | 1.35 | 1.77250/49.60 |  |
| 2 | 2.795 | 0.4 | air |  |
| 3 | 2.6177 | 1.1 | 1.77250/49.60 |  |
| 4 | 1.281 | 0.9427 | air |  |
| 5 | infinity | 0.2 | air | stop |
| 6 | 6.0933 | 5.7745 | gradient 1 |  |
| 7 | -2.8842 | 1.8214 | air |  |
| 8 | infinity | 0.75 | 1.48749/70.21 |  |
| 9 | infinity | 1.1901 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.7 | -1.4948E-02 | 1.5592E-03 | 4.219E-04 |
| 1 | 0.4861 | 1.71089 | -1.4371E-02 | 1.5592E-03 | 4.219E-04 |
| 1 | 0.6563 | 1.69533 | -1.5195E-02 | 1.5592E-03 | 4.219E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.59 | mm | 0.0104 | printed | heading of embodiment 12 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
