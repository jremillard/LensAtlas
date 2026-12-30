# Small camera lens with one gradient-glass lens, embodiment 8

- lens: US5973850A/embodiment-8
- source: US5973850A
- example: Embodiment 8
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.14
- f_number: 2.0
- half_field_deg: 31.05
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
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.05 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -19.6459 | 0.9 | 1.83400/37.17 | asphere |
| 2 | -6.7757 | 0.05 | air |  |
| 3 | 3.4584 | 0.8 | 1.56907/71.30 |  |
| 4 | 1.6265 | 1.2384 | air |  |
| 5 | infinity | 1.2368 | air | stop |
| 6 | infinity | 2.2372 | gradient 1 |  |
| 7 | -2.9732 | 1.6179 | air |  |
| 8 | infinity | 0.75 | 1.48749/70.21 |  |
| 9 | infinity | 1.1903 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -3.341E-03 | 1.7516E-04 | -8.3062E-06 |

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.8 | -2.0124E-02 | 1.1965E-03 | 3.4283E-04 |
| 1 | 0.4861 | 1.8112 | -1.895E-02 | 1.1965E-03 | 3.4283E-04 |
| 1 | 0.6563 | 1.7952 | -2.0628E-02 | 1.1965E-03 | 3.4283E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.14 | mm | 0.0126 | printed | heading of embodiment 8 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
