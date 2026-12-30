# Small camera lens with one gradient-glass lens, embodiment 22

- lens: US5973850A/embodiment-22
- source: US5973850A
- example: Embodiment 22
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.52
- f_number: 2.8
- half_field_deg: 28.25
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
- Half field: 28.25 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | air | stop |
| 2 | -6.5217 | 0.5 | 1.88300/40.78 |  |
| 3 | -3.3361 | 0.9532 | air |  |
| 4 | -1.2433 | 1.3987 | 1.69895/30.12 |  |
| 5 | -1.9908 | 0.1 | air |  |
| 6 | -24.6308 | 3.6086 | gradient 1 |  |
| 7 | -4.6261 | 1.887 | air |  |
| 8 | infinity | 0.75 | 1.48749/70.21 |  |
| 9 | infinity | 1.1902 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.65 | -1.4474E-02 | 3.6204E-04 | 2.8814E-05 |
| 1 | 0.4861 | 1.66083 | -1.3967E-02 | 3.6204E-04 | 2.8814E-05 |
| 1 | 0.6563 | 1.64536 | -1.4691E-02 | 3.6204E-04 | 2.8814E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.52 | mm | 0.0141 | printed | heading of embodiment 22 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints N20 of the F line as -0.033967. The printed dispersion of this term asks for
  -0.013967, so this is taken for a misprint and corrected here.
- The table was read by an AI from the text of the patent and traced before it was taken.
