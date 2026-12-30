# Small camera lens with one gradient-glass lens, embodiment 19

- lens: US5973850A/embodiment-19
- source: US5973850A
- example: Embodiment 19
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.34
- f_number: 2.8
- half_field_deg: 29.6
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
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.6 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air | stop |
| 2 | 8.3724 | 0.6 | 1.77250/49.60 |  |
| 3 | -6.4998 | 0.6004 | air | asphere |
| 4 | -1.3705 | 3.0666 | gradient 1 |  |
| 5 | -2.6175 | 0.05 | air |  |
| 6 | 4.5221 | 0.4 | 1.84666/23.78 |  |
| 7 | 2.4448 | 1.7896 | 1.74100/52.65 |  |
| 8 | 8.1154 | 0.5251 | air |  |
| 9 | infinity | 0.75 | 1.48749/70.21 |  |
| 10 | infinity | 1.1901 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -3.5905E-02 | 1.6008E-01 | -4.3928E-01 | 4.0592E-01 |

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.68 | -1.8152E-02 | 6.6614E-04 | 3.9599E-04 |
| 1 | 0.4861 | 1.69013 | -1.8152E-02 | 6.6614E-04 | 3.9599E-04 |
| 1 | 0.6563 | 1.67566 | -1.8152E-02 | 6.6614E-04 | 3.9599E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.34 | mm | 0.0134 | printed | heading of embodiment 19 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
