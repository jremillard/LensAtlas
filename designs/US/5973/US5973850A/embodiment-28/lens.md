# Small camera lens with one gradient-glass lens, embodiment 28

- lens: US5973850A/embodiment-28
- source: US5973850A
- example: Embodiment 28
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.02
- f_number: 2.6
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
- Field: image heights up to 1.85.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2 | air | stop |
| 2 | 3.0004 | 1.1 | 1.84666/23.78 |  |
| 3 | 1.9583 | 0.55 | air |  |
| 4 | -11.0859 | 6.0725 | gradient 1 |  |
| 5 | -4.3117 | 0.2 | air |  |
| 6 | 14.8211 | 1 | 1.77250/49.60 |  |
| 7 | infinity | 2.1865 | air |  |
| 8 | infinity | 0.75 | 1.48749/70.21 |  |
| 9 | infinity | 1.1904 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.77 | -9.8448E-03 | -5.8562E-05 | -1.4079E-05 |
| 1 | 0.4861 | 1.78347 | -9.5555E-03 | -5.8562E-05 | -1.4079E-05 |
| 1 | 0.6563 | 1.76422 | -9.9688E-03 | -5.8562E-05 | -1.4079E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.02 | mm | 0.0161 | printed | heading of embodiment 28 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
