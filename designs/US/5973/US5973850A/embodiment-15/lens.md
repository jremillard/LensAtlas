# Small camera lens with one gradient-glass lens, embodiment 15

- lens: US5973850A/embodiment-15
- source: US5973850A
- example: Embodiment 15
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.57
- f_number: 2.8
- half_field_deg: 29.15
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
- Half field: 29.15 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.498 | 0.78 | 1.88300/40.78 |  |
| 2 | 1.5033 | 0.75 | air |  |
| 3 | infinity | 0.2 | air | stop |
| 4 | 3.2307 | 0.6 | 1.76182/26.55 |  |
| 5 | 2.6645 | 0.3 | air |  |
| 6 | -38.9333 | 4.4475 | gradient 1 |  |
| 7 | -3.0418 | 3.0516 | air |  |
| 8 | infinity | 0.75 | 1.48749/70.21 |  |
| 9 | infinity | 1.19 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.68 | -1.755E-02 | 2.1285E-04 | 3.5758E-05 |
| 1 | 0.4861 | 1.69133 | -1.7157E-02 | 2.1285E-04 | 3.5758E-05 |
| 1 | 0.6563 | 1.67514 | -1.7719E-02 | 2.1285E-04 | 3.5758E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.57 | mm | 0.0143 | printed | heading of embodiment 15 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
