# Small camera lens with one gradient-glass lens, embodiment 40

- lens: US5973850A/embodiment-40
- source: US5973850A
- example: Embodiment 40
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.5
- f_number: 2.8
- half_field_deg: 26.9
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
- Half field: 26.9 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -21.4456 | 0.8 | 1.84666/23.78 |  |
| 2 | -4.9066 | 0.5 | air |  |
| 3 | infinity | 0.5199 | air | stop |
| 4 | -1.7092 | 5.2494 | gradient 1 |  |
| 5 | -3.0713 | 0.05 | air |  |
| 6 | 7.3 | 2.3809 | 1.88300/40.78 |  |
| 7 | 4.9758 | 0.6 | air |  |
| 8 | infinity | 0.75 | 1.48749/70.21 |  |
| 9 | infinity | 1.1897 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.64 | -1.8357E-02 | 5.0858E-04 | 1.7243E-04 |
| 1 | 0.4861 | 1.65067 | -1.7843E-02 | 5.0858E-04 | 1.7243E-04 |
| 1 | 0.6563 | 1.63543 | -1.8578E-02 | 5.0858E-04 | 1.7243E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.5 | mm | 0.05 | printed | heading of embodiment 40 (tolerance: the rounding of the printed value) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
