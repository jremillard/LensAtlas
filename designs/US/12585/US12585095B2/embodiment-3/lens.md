# Small fast projection lens f/1.1, 4.6 mm, embodiment 3

- lens: US12585095B2/embodiment-3
- source: US12585095B2
- example: Table 3 in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.6
- f_number: 1.1
- wavelength_um: 0.5876
- reading: AI

## Description

Three plastic lenses for a small projector, with the stop in front and a glass plate over the
display. By Nissei Technology Corporation, from the patent "Projection optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.577 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.124 | 1.312 | 1.545 / 56 | element 1, asphere |
| 2 | 124.096 | 1.93 | air | asphere |
| 3 | -1.061 | 0.381 | 1.636 / 24 | element 2, asphere |
| 4 | -1.15 | 0.065 | air | asphere |
| 5 | 3.82 | 1.554 | 1.636 / 24 | element 3, asphere |
| 6 | 4.805 | 0.858 | air | asphere |
| 7 | infinity | 0.7 | 1.516 / 64.1 | element 4 |
| 8 | infinity | 0.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.7324 | -1.259E-03 | 2.919E-03 | -1.905E-03 | 4.359E-04 | -4.51E-05 | 0 |
| 2 | -4.761 | -4.363E-03 | 1.13E-03 | -1.129E-03 | 2.267E-04 | -1.936E-05 | 0 |
| 3 | -0.8857 | 6.407E-02 | -1.779E-02 | 2.476E-02 | -8.444E-03 | 9.533E-04 | 0 |
| 4 | -2.519 | -6.779E-02 | 2.771E-02 | 2.484E-03 | -3.883E-04 | -4.04E-04 | 7.779E-05 |
| 5 | 0.8146 | -2.28E-02 | 6.046E-03 | -1.953E-03 | 3.601E-04 | -4.354E-05 | 2.249E-06 |
| 6 | 0.003757 | -3.567E-02 | 1.119E-02 | -2.848E-03 | 3.973E-04 | -3.128E-05 | 1.061E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 4.6 | mm | 0.046 | printed | Table 3 in text.md |
| image | distance of the image from the last surface | object at infinity | 0.2 | mm | 0.13 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent counts the stop as surface 1; surface 1 here is its surface 2.
- The printed focal lengths of the lens and of its elements are about 0.8 % shorter than those from
  the table. They seem to belong to a shorter wavelength than the printed indices (d line).
- The distance of the projection surface is not printed. The image is calculated for an object at
  infinity.
- Rays at the edge of the pupil miss the picture from about 15 degrees on; the rims of the lenses
  must cut them off.
- The table was read by an AI from the text of the patent and traced before it was taken.
