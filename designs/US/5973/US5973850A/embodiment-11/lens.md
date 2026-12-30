# Small camera lens with one gradient-glass lens, embodiment 11

- lens: US5973850A/embodiment-11
- source: US5973850A
- example: Embodiment 11
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.07
- f_number: 2.8
- half_field_deg: 32.4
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
- Half field: 32.4 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -52.6988 | 0.6 | 1.69680/55.53 |  |
| 2 | 2.026 | 1.2468 | air |  |
| 3 | 4.6995 | 0.6 | 1.88300/40.78 |  |
| 4 | -3.9734 | 0.2442 | air |  |
| 5 | infinity | 0.3406 | air | stop |
| 6 | -3.3187 | 7.9754 | gradient 1 |  |
| 7 | -11.9444 | 0.1 | air |  |
| 8 | infinity | 0.75 | 1.48749/70.21 |  |
| 9 | infinity | 1.1902 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.65 | -1.8001E-02 | 8.0872E-04 | 6.8852E-05 |
| 1 | 0.4861 | 1.66011 | -1.7892E-02 | 8.0872E-04 | 6.8852E-05 |
| 1 | 0.6563 | 1.64567 | -1.8047E-02 | 8.0872E-04 | 6.8852E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.07 | mm | 0.0123 | printed | heading of embodiment 11 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints N60 of the F line as 7.8852e-05. The other lines, which all have the same value,
  asks for 6.8852e-05, so this is taken for a misprint and corrected here.
- The table was read by an AI from the text of the patent and traced before it was taken.
