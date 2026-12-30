# Small camera lens with one gradient-glass lens, embodiment 4

- lens: US5973850A/embodiment-4
- source: US5973850A
- example: Embodiment 4
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.0
- f_number: 2.8
- half_field_deg: 32.5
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
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.5 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.5983 | 1 | 1.84666/23.78 |  |
| 2 | 164.7782 | 0.1 | air |  |
| 3 | 17.0366 | 0.7 | 1.78800/47.38 |  |
| 4 | 1.9781 | 2.2073 | air |  |
| 5 | infinity | 1.1207 | air | stop |
| 6 | infinity | 4.9793 | gradient 1 |  |
| 7 | -3.8179 | 1 | air |  |
| 8 | infinity | 1.818 | 1.51633/64.15 |  |
| 9 | infinity | 1.6 | air |  |
| 10 | infinity | 0.75 | 1.48749/70.21 |  |
| 11 | infinity | 1.1906 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.7 | -1.1339E-02 | 4.8463E-04 | 3.7447E-05 |
| 1 | 0.4861 | 1.71089 | -1.0988E-02 | 4.8463E-04 | 3.7447E-05 |
| 1 | 0.6563 | 1.69533 | -1.149E-02 | 4.8463E-04 | 3.7447E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3 | mm | 0.012 | printed | heading of embodiment 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
