# Small fast projection lens f/1.1, 4.6 mm, embodiment 5

- lens: US12585095B2/embodiment-5
- source: US12585095B2
- example: Table 5 in text.md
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
- Stop: 0.643 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.975 | 1.302 | 1.545 / 56 | element 1, asphere |
| 2 | 29.868 | 1.858 | air | asphere |
| 3 | -1.039 | 0.433 | 1.636 / 24 | element 2, asphere |
| 4 | -1.2 | 0.065 | air | asphere |
| 5 | 3.229 | 1.33 | 1.636 / 24 | element 3, asphere |
| 6 | 5.358 | 1.11 | air | asphere |
| 7 | infinity | 0.7 | 1.516 / 64.1 | element 4 |
| 8 | infinity | 0.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.8097 | -3.447E-03 | 4.555E-03 | -2.147E-03 | 4.571E-04 | -4.593E-05 | 0 |
| 2 | -5.01 | -6.084E-03 | 1.964E-03 | -1.068E-03 | 1.591E-04 | -1.183E-05 | 0 |
| 3 | -0.8369 | 9.149E-02 | -2.67E-02 | 2.476E-02 | -8.081E-03 | 9.414E-04 | 0 |
| 4 | -2.452 | -5.077E-02 | 2.268E-02 | 2.078E-03 | -8.299E-04 | -1.324E-04 | 4.267E-05 |
| 5 | -0.9256 | -2.152E-02 | 8.693E-03 | -2.465E-03 | 3.974E-04 | -3.249E-05 | 1.01E-06 |
| 6 | 0.4819 | -3.239E-02 | 1.178E-02 | -3.011E-03 | 4.276E-04 | -3.137E-05 | 8.91E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 4.6 | mm | 0.046 | printed | Table 5 in text.md |
| image | distance of the image from the last surface | object at infinity | 0.2 | mm | 0.13 | printed | Table 5 in text.md |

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
