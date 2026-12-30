# Small camera lens with one gradient-glass lens, embodiment 33

- lens: US5973850A/embodiment-33
- source: US5973850A
- example: Embodiment 33
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.24
- f_number: 2.8
- half_field_deg: 24.75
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
- Half field: 24.75 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2 | air | stop |
| 2 | -6.1182 | 8.0353 | gradient 1 |  |
| 3 | -3.9652 | 0.1 | air |  |
| 4 | 7.9186 | 1 | 1.84666/23.78 |  |
| 5 | 5.6744 | 0.3 | air |  |
| 6 | 6.7751 | 0.9 | 1.88300/40.78 |  |
| 7 | 5.02 | 0.6 | air |  |
| 8 | infinity | 0.75 | 1.48749/70.21 |  |
| 9 | infinity | 1.1827 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.6 | -1.1573E-02 | 2.187E-04 | 4.1983E-05 |
| 1 | 0.4861 | 1.60875 | -1.1605E-02 | 2.187E-04 | 4.1983E-05 |
| 1 | 0.6563 | 1.59625 | -1.156E-02 | 2.187E-04 | 4.1983E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.24 | mm | 0.017 | printed | heading of embodiment 33 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
