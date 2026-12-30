# Small camera lens with one gradient-glass lens, embodiment 42

- lens: US5973850A/embodiment-42
- source: US5973850A
- example: Embodiment 42
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.2
- f_number: 2.8
- half_field_deg: 31.9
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
- Half field: 31.9 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.4222 | 0.8 | 1.78470/26.30 |  |
| 2 | -14.6679 | 1.4043 | air |  |
| 3 | infinity | 0.3674 | air | stop |
| 4 | -1.9719 | 3.5687 | 1.83481/42.72 |  |
| 5 | -3.0383 | 0.15 | air |  |
| 6 | 3.6203 | 2.4626 | gradient 1 |  |
| 7 | 4.9906 | 0.8 | air |  |
| 8 | infinity | 0.75 | 1.48749/70.21 |  |
| 9 | infinity | 1.1901 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.58 | -1.5694E-02 | -3.3988E-04 | 4.2259E-05 |
| 1 | 0.4861 | 1.58781 | -1.5257E-02 | -3.3988E-04 | 4.2259E-05 |
| 1 | 0.6563 | 1.57665 | -1.5882E-02 | -3.3988E-04 | 4.2259E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.2 | mm | 0.05 | printed | heading of embodiment 42 (tolerance: the rounding of the printed value) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
