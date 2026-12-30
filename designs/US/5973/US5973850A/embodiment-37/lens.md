# Small camera lens with one gradient-glass lens, embodiment 37

- lens: US5973850A/embodiment-37
- source: US5973850A
- example: Embodiment 37
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.37
- f_number: 2.8
- half_field_deg: 24.85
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
- Half field: 24.85 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2 | air | stop |
| 2 | -4.125 | 4.8867 | gradient 1 |  |
| 3 | -8.7362 | 0.65 | air |  |
| 4 | -5.4661 | 1 | 1.81600/46.62 |  |
| 5 | -3.5559 | 3.3703 | air |  |
| 6 | infinity | 0.75 | 1.48749/70.21 |  |
| 7 | infinity | 1.1884 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.75 | -1.8462E-02 | 9.1003E-04 | 1.5212E-04 |
| 1 | 0.4861 | 1.7605 | -1.8269E-02 | 9.1003E-04 | 1.5212E-04 |
| 1 | 0.6563 | 1.7455 | -1.8545E-02 | 9.1003E-04 | 1.5212E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.37 | mm | 0.0175 | printed | heading of embodiment 37 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
