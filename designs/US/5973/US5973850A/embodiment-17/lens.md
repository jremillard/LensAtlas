# Small camera lens with one gradient-glass lens, embodiment 17

- lens: US5973850A/embodiment-17
- source: US5973850A
- example: Embodiment 17
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.81
- f_number: 2.8
- half_field_deg: 27.75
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
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.75 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.6141 | 0.8 | 1.56907/71.30 |  |
| 2 | 2.7054 | 1.7762 | air |  |
| 3 | infinity | 1.3145 | air | stop |
| 4 | infinity | 8.1554 | gradient 1 |  |
| 5 | -5.5218 | 1 | air |  |
| 6 | infinity | 1.6 | 1.51633/64.15 |  |
| 7 | infinity | 2.02 | 1.51633/64.15 |  |
| 8 | infinity | 1.6 | air |  |
| 9 | infinity | 0.75 | 1.48749/70.21 |  |
| 10 | infinity | 1.0009 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.7 | -7.3313E-03 | 1.0613E-04 | 2.9899E-06 |
| 1 | 0.4861 | 1.71089 | -7.1636E-03 | 1.0613E-04 | 2.9899E-06 |
| 1 | 0.6563 | 1.69533 | -7.4031E-03 | 1.0613E-04 | 2.9899E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.81 | mm | 0.0152 | printed | heading of embodiment 17 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
