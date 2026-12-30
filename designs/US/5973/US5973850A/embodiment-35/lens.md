# Small camera lens with one gradient-glass lens, embodiment 35

- lens: US5973850A/embodiment-35
- source: US5973850A
- example: Embodiment 35
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.11
- f_number: 2.8
- half_field_deg: 26.05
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
- Half field: 26.05 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air | stop |
| 2 | -10.4215 | 0.7 | 1.71999/50.25 |  |
| 3 | -3.8884 | 0.6652 | air |  |
| 4 | -2.3624 | 10.2352 | gradient 1 |  |
| 5 | 17.3389 | 0.5 | air |  |
| 6 | infinity | 0.75 | 1.48749/70.21 |  |
| 7 | infinity | 1.1901 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.7 | -2.1513E-02 | 1.893E-04 | 5.9305E-07 |
| 1 | 0.4861 | 1.71167 | -2.1625E-02 | 1.893E-04 | 5.9305E-07 |
| 1 | 0.6563 | 1.695 | -2.1465E-02 | 1.893E-04 | 5.9305E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.11 | mm | 0.0164 | printed | heading of embodiment 35 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
