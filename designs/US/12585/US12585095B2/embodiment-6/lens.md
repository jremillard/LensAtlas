# Small fast projection lens f/1.05, 4.6 mm, embodiment 6

- lens: US12585095B2/embodiment-6
- source: US12585095B2
- example: Table 6 in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.6
- f_number: 1.05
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
- Stop: 1.132 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.74 | 1.716 | 1.545 / 56 | element 1, asphere |
| 2 | 15.67 | 1.426 | air | asphere |
| 3 | -1.603 | 0.557 | 1.651 / 21.5 | element 2, asphere |
| 4 | -1.722 | 0.103 | air | asphere |
| 5 | 3.73 | 1.762 | 1.545 / 56 | element 3, asphere |
| 6 | 5.753 | 0.514 | air | asphere |
| 7 | infinity | 0.7 | 1.516 / 64.1 | element 4 |
| 8 | infinity | 0.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.1539 | -1.839E-03 | 4.8E-04 | -1.134E-04 | -4.558E-06 | 2.602E-06 | 4.437E-08 |
| 2 | 0.9999 | 5.828E-03 | -3.273E-04 | 3.526E-05 | 2.648E-05 | -1.142E-06 | -2.602E-07 |
| 3 | -0.4537 | 7.969E-03 | 1.253E-02 | 3.411E-04 | 2.982E-05 | -5.299E-05 | 0 |
| 4 | -2.834 | -5.06E-02 | 1.97E-02 | -4.553E-04 | -4.578E-04 | 7.688E-05 | 0 |
| 5 | 0.6752 | -1.546E-02 | 4.54E-03 | -8.779E-04 | 1.852E-05 | 1.397E-05 | -1.483E-06 |
| 6 | 1 | -2.515E-02 | 4.703E-03 | -3.567E-04 | 1.974E-06 | -2.498E-06 | 2.021E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 4.6 | mm | 0.046 | printed | Table 6 in text.md |
| image | distance of the image from the last surface | object at infinity | 0.2 | mm | 0.13 | printed | Table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 17.79 mm for the third lens; its table gives 14.89 mm. The focal length of the
  whole lens follows from the table, so 17.79 seems copied from example 3 (17.82).
- The patent counts the stop as surface 1; surface 1 here is its surface 2.
- The printed focal lengths of the lens and of its elements are about 0.8 % shorter than those from
  the table. They seem to belong to a shorter wavelength than the printed indices (d line).
- The distance of the projection surface is not printed. The image is calculated for an object at
  infinity.
- Rays at the edge of the pupil miss the picture from about 15 degrees on; the rims of the lenses
  must cut them off.
- The table was read by an AI from the text of the patent and traced before it was taken.
