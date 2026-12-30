# Small fast projection lens f/1.1, 4.6 mm, embodiment 1

- lens: US12585095B2/embodiment-1
- source: US12585095B2
- example: Table 1 in text.md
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
- Stop: 0.667 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.83 | 1.44 | 1.545 / 56 | element 1, asphere |
| 2 | 35.036 | 1.636 | air | asphere |
| 3 | -1.05 | 0.431 | 1.636 / 24 | element 2, asphere |
| 4 | -1.181 | 0.065 | air | asphere |
| 5 | 3.547 | 1.445 | 1.636 / 24 | element 3, asphere |
| 6 | 4.383 | 0.931 | air | asphere |
| 7 | infinity | 0.7 | 1.516 / 64.1 | element 4 |
| 8 | infinity | 0.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.6703 | -1.138E-03 | 3.2E-03 | -1.843E-03 | 4.352E-04 | -5.124E-05 | 0 |
| 2 | -5 | -5.24E-03 | 8.058E-04 | -1.171E-03 | 2.268E-04 | -1.784E-05 | 0 |
| 3 | -0.886 | 6.397E-02 | -1.751E-02 | 2.478E-02 | -8.481E-03 | 9.646E-04 | 0 |
| 4 | -2.581 | -6.725E-02 | 2.759E-02 | 2.443E-03 | -3.322E-04 | -3.589E-04 | 7.537E-05 |
| 5 | -0.3236 | -2.686E-02 | 6.547E-03 | -1.784E-03 | 3.428E-04 | -4.961E-05 | 3.278E-06 |
| 6 | -5.494 | -3.663E-02 | 1.173E-02 | -2.885E-03 | 3.926E-04 | -3.093E-05 | 1.087E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 4.57 | mm | 0.046 | printed | Table 1 in text.md |
| image | distance of the image from the last surface | object at infinity | 0.2 | mm | 0.13 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K of surface 6 (seventh in the patent) is printed "0-5.494E+00"; read as -5.494.
- The patent counts the stop as surface 1; surface 1 here is its surface 2.
- The printed focal lengths of the lens and of its elements are about 0.8 % shorter than those from
  the table. They seem to belong to a shorter wavelength than the printed indices (d line).
- The distance of the projection surface is not printed. The image is calculated for an object at
  infinity.
- Rays at the edge of the pupil miss the picture from about 15 degrees on; the rims of the lenses
  must cut them off.
- The table was read by an AI from the text of the patent and traced before it was taken.
