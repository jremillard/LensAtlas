# Small camera lens with one gradient-glass lens, embodiment 26

- lens: US5973850A/embodiment-26
- source: US5973850A
- example: Embodiment 26
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.79
- f_number: 2.8
- half_field_deg: 26.65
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
- Half field: 26.65 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2693 | air | stop |
| 2 | -3.5315 | 0.35 | 1.54814/45.78 |  |
| 3 | 2.3618 | 0.8 | 1.88300/40.78 |  |
| 4 | -2.7122 | 0.4 | air |  |
| 5 | -1.6259 | 5.2179 | gradient 1 |  |
| 6 | -3.6461 | 1.1191 | air |  |
| 7 | infinity | 0.75 | 1.48749/70.21 |  |
| 8 | infinity | 1.1901 | air |  |
| 9 | infinity | -7.74526e-05 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.65 | -1.8137E-02 | 8.6479E-04 | 6.6686E-05 |
| 1 | 0.4861 | 1.66083 | -1.782E-02 | 8.6479E-04 | 6.6686E-05 |
| 1 | 0.6563 | 1.64536 | -1.8273E-02 | 8.6479E-04 | 6.6686E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.79 | mm | 0.0152 | printed | heading of embodiment 26 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
