# Small camera lens with one gradient-glass lens, embodiment 21

- lens: US5973850A/embodiment-21
- source: US5973850A
- example: Embodiment 21
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.84
- f_number: 2.8
- half_field_deg: 26.7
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
- Half field: 26.7 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2 | air | stop |
| 2 | 30.5251 | 1 | 1.88300/40.78 |  |
| 3 | -4.4735 | 0.495 | air |  |
| 4 | -2.4236 | 4.7639 | 1.88300/40.78 |  |
| 5 | -4.0027 | 0.15 | air |  |
| 6 | 6.5997 | 2.4181 | gradient 1 |  |
| 7 | 5.8898 | 0.8 | air |  |
| 8 | infinity | 0.75 | 1.48749/70.21 |  |
| 9 | infinity | 1.1897 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.58 | -1.8284E-02 | 2.1401E-05 | 6.3733E-05 |
| 1 | 0.4861 | 1.58781 | -1.7735E-02 | 2.1401E-05 | 6.3733E-05 |
| 1 | 0.6563 | 1.57665 | -1.852E-02 | 2.1401E-05 | 6.3733E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.84 | mm | 0.0154 | printed | heading of embodiment 21 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
