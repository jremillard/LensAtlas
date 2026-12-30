# Small camera lens with one gradient-glass lens, embodiment 30

- lens: US5973850A/embodiment-30
- source: US5973850A
- example: Embodiment 30
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.13
- f_number: 2.8
- half_field_deg: 26.15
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
- Half field: 26.15 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.8438 | air | stop |
| 2 | -2.977 | 4.4968 | gradient 1 |  |
| 3 | -3.956 | 0.1 | air |  |
| 4 | 4.181 | 2.4922 | 1.61800/63.39 |  |
| 5 | 4.3737 | 0.7 | air |  |
| 6 | 7.5621 | 1 | 1.65160/58.52 |  |
| 7 | 9.3836 | 0.55 | air |  |
| 8 | infinity | 0.75 | 1.48749/70.21 |  |
| 9 | infinity | 1.1884 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.6 | -1.1209E-02 | -1.1748E-04 | 2.4238E-05 |
| 1 | 0.4861 | 1.61077 | -1.0895E-02 | -1.1748E-04 | 2.4238E-05 |
| 1 | 0.6563 | 1.59538 | -1.1344E-02 | -1.1748E-04 | 2.4238E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.13 | mm | 0.0165 | printed | heading of embodiment 30 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
