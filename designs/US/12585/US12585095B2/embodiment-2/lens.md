# Small fast projection lens f/1.1, 4.6 mm, embodiment 2

- lens: US12585095B2/embodiment-2
- source: US12585095B2
- example: Table 2 in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.57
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
- Stop: 0.958 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.742 | 1.304 | 1.545 / 56 | element 1, asphere |
| 2 | 21.483 | 1.598 | air | asphere |
| 3 | -1.965 | 0.658 | 1.636 / 24 | element 2, asphere |
| 4 | -1.843 | 0.058 | air | asphere |
| 5 | 5.67 | 1.765 | 1.636 / 24 | element 3, asphere |
| 6 | 5.217 | 0.553 | air | asphere |
| 7 | infinity | 0.7 | 1.516 / 64.1 | element 4 |
| 8 | infinity | 0.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.2342 | -1.234E-03 | -6.121E-04 | 7.252E-05 | -5.481E-06 | -1.399E-06 | 0 |
| 2 | -4.997 | 3.52E-03 | -6.229E-04 | 1.151E-04 | 2.206E-06 | -1.86E-08 | 0 |
| 3 | -0.1117 | -1.102E-02 | 1.854E-02 | -1.102E-03 | -2.235E-05 | 1.105E-05 | 0 |
| 4 | -4.539 | -6.495E-02 | 2.393E-02 | -7.746E-04 | -7.474E-04 | 1.484E-04 | -1.317E-06 |
| 5 | 1.011 | -8.386E-03 | 1.855E-03 | -2.023E-04 | -8.22E-05 | 1.37E-05 | -5.206E-07 |
| 6 | 0.2797 | -3.215E-02 | 9.15E-03 | -1.743E-03 | 1.299E-04 | -1.892E-06 | -1.286E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 4.57 | mm | 0.046 | printed | Table 2 in text.md |
| image | distance of the image from the last surface | object at infinity | 0.2 | mm | 0.13 | printed | Table 2 in text.md |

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
