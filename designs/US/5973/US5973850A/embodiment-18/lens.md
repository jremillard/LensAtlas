# Small camera lens with one gradient-glass lens, embodiment 18

- lens: US5973850A/embodiment-18
- source: US5973850A
- example: Embodiment 18
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.51
- f_number: 2.8
- half_field_deg: 28.5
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
- Half field: 28.5 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.15 | air | stop |
| 2 | -4.2775 | 0.5 | 1.88300/40.78 |  |
| 3 | -2.2363 | 0.3 | air |  |
| 4 | -1.605 | 0.4 | 1.62004/36.26 |  |
| 5 | 2.5841 | 1 | 1.88300/40.78 |  |
| 6 | -2.965 | 0.25 | air |  |
| 7 | -2.2178 | 3.9757 | gradient 1 |  |
| 8 | -3.5973 | 1.5185 | air |  |
| 9 | infinity | 0.75 | 1.48749/70.21 |  |
| 10 | infinity | 1.19 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.65 | -2.0714E-02 | 9.1885E-04 | 1.6164E-04 |
| 1 | 0.4861 | 1.66083 | -2.0424E-02 | 9.1885E-04 | 1.6164E-04 |
| 1 | 0.6563 | 1.64536 | -2.0838E-02 | 9.1885E-04 | 1.6164E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.51 | mm | 0.014 | printed | heading of embodiment 18 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
