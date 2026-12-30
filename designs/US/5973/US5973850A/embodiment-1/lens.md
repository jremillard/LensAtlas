# Small camera lens with one gradient-glass lens, embodiment 1

- lens: US5973850A/embodiment-1
- source: US5973850A
- example: Embodiment 1
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.27
- f_number: 2.8
- half_field_deg: 39.5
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
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.5 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.553 | 1 | 1.84666/23.78 |  |
| 2 | 7.2949 | 0.1 | air |  |
| 3 | 2.5193 | 0.6844 | 1.88300/40.78 |  |
| 4 | 0.7524 | 0.885 | air |  |
| 5 | infinity | 0.3 | air |  |
| 6 | infinity | 0.05 | air | stop |
| 7 | -6.6704 | 0.6 | 1.49700/81.61 |  |
| 8 | -1.2025 | 0.1 | air |  |
| 9 | infinity | 4.763 | gradient 1 |  |
| 10 | -3.1659 | 0.1 | air |  |
| 11 | infinity | 0.75 | 1.48749/70.21 |  |
| 12 | infinity | 1.19 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.65 | -1.7533E-02 | 2.4961E-03 | 7.0121E-05 |
| 1 | 0.4861 | 1.66011 | -1.7436E-02 | 2.4961E-03 | 7.0121E-05 |
| 1 | 0.6563 | 1.64567 | -1.7575E-02 | 2.4961E-03 | 7.0121E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.27 | mm | 0.00908 | printed | heading of embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
