# Small camera lens with one gradient-glass lens, embodiment 39

- lens: US5973850A/embodiment-39
- source: US5973850A
- example: Embodiment 39
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.15
- f_number: 2.8
- half_field_deg: 31.45
- wavelength_um: 0.5876
- reading: AI

## Description

A small lens for a video or phone camera. One of its lenses has a gradient: its index falls from the
axis to the edge and does part of the focusing. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.45 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.0969 | 0.7 | 1.84666/23.78 |  |
| 2 | -30.0731 | 1.0005 | air |  |
| 3 | infinity | 0.5934 | air | stop |
| 4 | -1.4531 | 2.4469 | gradient 1 |  |
| 5 | -2.3769 | 0.05 | air |  |
| 6 | 3.1021 | 1.5652 | 1.69680/55.53 | asphere |
| 7 | 8.8986 | 0.5 | air |  |
| 8 | infinity | 0.75 | 1.48749/70.21 |  |
| 9 | infinity | 1.1901 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.0406E-03 | -1.1767E-03 | 1.6092E-04 | -1.2601E-05 |

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.64 | -1.7068E-02 | -8.2755E-05 | -2.6214E-05 |
| 1 | 0.4861 | 1.65067 | -1.659E-02 | -8.2755E-05 | -2.6214E-05 |
| 1 | 0.6563 | 1.63543 | -1.7273E-02 | -8.2755E-05 | -2.6214E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.15 | mm | 0.0126 | printed | heading of embodiment 39 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
