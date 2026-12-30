# Small camera lens with one gradient-glass lens, embodiment 6

- lens: US5973850A/embodiment-6
- source: US5973850A
- example: Embodiment 6
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.64
- f_number: 2.8
- half_field_deg: 34.05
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
- Stop: 2.1619 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.05 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.9123 | 1 | 1.84666/23.78 |  |
| 2 | 18.2873 | 0.1 | air |  |
| 3 | 4.6913 | 0.7 | 1.77250/49.60 |  |
| 4 | 1.4914 | 0.6 | air |  |
| 5 | infinity | 0.1 | air |  |
| 6 | -4.4328 | 7.4209 | gradient 1 |  |
| 7 | -2.7924 | 1.9062 | air |  |
| 8 | infinity | 0.75 | 1.48749/70.21 |  |
| 9 | infinity | 1.1902 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.65 | -1.7286E-02 | 1.5861E-03 | 2.5037E-04 |
| 1 | 0.4861 | 1.66011 | -1.7181E-02 | 1.5861E-03 | 2.5037E-04 |
| 1 | 0.6563 | 1.64567 | -1.7331E-02 | 1.5861E-03 | 2.5037E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.64 | mm | 0.0106 | printed | heading of embodiment 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts the aperture stop inside the gradient lens, 2.1619 mm behind its front
  surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
