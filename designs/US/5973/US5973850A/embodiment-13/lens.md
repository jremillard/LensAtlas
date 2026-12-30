# Small camera lens with one gradient-glass lens, embodiment 13

- lens: US5973850A/embodiment-13
- source: US5973850A
- example: Embodiment 13
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.64
- f_number: 2.8
- half_field_deg: 28.8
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
- Half field: 28.8 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.0342 | 0.85 | 1.80518/25.43 |  |
| 2 | 1.3259 | 0.45 | air | asphere |
| 3 | infinity | 0.2 | air | stop |
| 4 | -10.0164 | 6.3071 | gradient 1 |  |
| 5 | -3.6346 | 0.1 | air |  |
| 6 | -27.3485 | 1 | 1.74100/52.65 |  |
| 7 | -9.9029 | 2.3402 | air |  |
| 8 | infinity | 0.75 | 1.48749/70.21 |  |
| 9 | infinity | 1.1901 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -6.9685E-02 | 2.7911E-01 | -3.3381E-01 |

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.75 | -9.5571E-03 | 5.7265E-04 | 1.634E-05 |
| 1 | 0.4861 | 1.7605 | -9.2207E-03 | 5.7265E-04 | 1.634E-05 |
| 1 | 0.6563 | 1.7455 | -9.7013E-03 | 5.7265E-04 | 1.634E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.64 | mm | 0.0146 | printed | heading of embodiment 13 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
