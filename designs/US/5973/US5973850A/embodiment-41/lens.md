# Small camera lens with one gradient-glass lens, embodiment 41

- lens: US5973850A/embodiment-41
- source: US5973850A
- example: Embodiment 41
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.48
- f_number: 2.8
- half_field_deg: 29.65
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
- Half field: 29.65 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.9937 | 0.6 | 1.84666/23.78 |  |
| 2 | -3.4547 | 0.2 | air |  |
| 3 | infinity | 0.3 | air | stop |
| 4 | -2.1601 | 0.4 | 1.45600/90.31 |  |
| 5 | 6.4339 | 0.2 | air |  |
| 6 | 5.3428 | 4.5554 | gradient 1 |  |
| 7 | -3.007 | 1.7836 | air |  |
| 8 | infinity | 0.75 | 1.48749/70.21 |  |
| 9 | infinity | 1.19 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.64 | -1.1984E-02 | 8.5081E-04 | 3.1225E-04 |
| 1 | 0.4861 | 1.65067 | -1.1117E-02 | 8.5081E-04 | 3.1225E-04 |
| 1 | 0.6563 | 1.63543 | -1.2356E-02 | 8.5081E-04 | 3.1225E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.48 | mm | 0.0139 | printed | heading of embodiment 41 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
