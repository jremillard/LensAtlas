# Small camera lens with one gradient-glass lens, embodiment 25

- lens: US5973850A/embodiment-25
- source: US5973850A
- example: Embodiment 25
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.58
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
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.75 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2 | air | stop |
| 2 | infinity | 0.75 | 1.81600/46.62 |  |
| 3 | -3.954 | 0.4958 | air |  |
| 4 | -1.8736 | 5.5165 | gradient 1 |  |
| 5 | -3.681 | 0.1 | air |  |
| 6 | 8.7934 | 2.3198 | 1.88300/40.78 |  |
| 7 | 5.9738 | 0.7 | air |  |
| 8 | infinity | 0.75 | 1.48749/70.21 |  |
| 9 | infinity | 1.1892 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.8 | -1.5871E-02 | 5.5386E-04 | 6.2203E-05 |
| 1 | 0.4861 | 1.814 | -1.5506E-02 | 5.5386E-04 | 6.2203E-05 |
| 1 | 0.6563 | 1.794 | -1.6027E-02 | 5.5386E-04 | 6.2203E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.58 | mm | 0.0143 | printed | heading of embodiment 25 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
