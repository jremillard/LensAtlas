# Video zoom lens with a front lens graded along the axis, embodiment 5

- lens: US5579168A/embodiment-5
- source: US5579168A
- example: Embodiment 5
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A fast zoom lens for a video camera with a zoom range of 4 to 5. One lens of the fixed front group
is made of glass whose index changes along the axis, which corrects the spherical aberration at the
long end without an asphere. The plane plates stand for the filters. From Nikon.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Index of the gradients with the columns term and value: n(r, z) = sum of N_ij r^i z^j. The term
  N20 is the coefficient of r², N01 the one of z. r is the distance from the axis, z is measured
  from the vertex of the surface where the glass begins, positive to the right.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: see the table.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d5 | d10 | d12 |
|---|---|---|---|---|---|
| 1 | 11.88 | 1.24 | 0.91 | 26.3098 | 2.7716 |
| 2 | 27.88 | not given | 15.91 | 8.9698 | 5.1116 |
| 3 | 49.94 | 1.42 | 22.552 | 6.4878 | 0.9516 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.473 | 1.2 | 1.80518/25.5 |  |
| 2 | 28.319 | 9.38 | 1.58913/61.2 |  |
| 3 | -346.625 | 0.1 | air |  |
| 4 | 56.643 | 8.27 | gradient 1 |  |
| 5 | 59.548 | d5 | air |  |
| 6 | 121.943 | 0.9 | 1.51823/59.0 |  |
| 7 | 12.571 | 4.8 | air |  |
| 8 | -18.411 | 0.9 | 1.51823/59.0 |  |
| 9 | 16.756 | 2.3 | 1.80518/25.5 |  |
| 10 | 54.952 | d10 | air |  |
| 11 | -23.953 | 1 | 1.51823/59.0 |  |
| 12 | -145.136 | d12 | air |  |
| 13 | 19.715 | 4.4 | 1.69680/55.5 |  |
| 14 | 228.515 | 4.29 | air |  |
| 15 | 91.944 | 3 | 1.49108/57.6 |  |
| 16 | 224.917 | 12.07 | air | asphere |
| 17 | 68.021 | 1 | 1.84666/23.8 |  |
| 18 | 16.822 | 5.5 | 1.69680/55.5 |  |
| 19 | -96.803 | 0.5 | air |  |
| 20 | 27.242 | 4.6 | 1.58913/61.2 |  |
| 21 | -45.391 | 8.48 | air |  |
| 22 | infinity | 1.35 | 1.54440/70.7 |  |
| 23 | infinity | 1.65 | 1.51680/64.1 |  |
| 24 | infinity | 0.53 | 1.54440/70.7 |  |
| 25 | infinity | 2.64 | 1.54440/70.7 |  |
| 26 | infinity | 6.44 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | 0 | 7.7949E-05 | 1.5516E-07 | 2.0807E-10 | 4.9439E-12 |

| gradient | wavelength (um) | term | value |
|---|---|---|---|
| 1 | 0.5876 | N00 | 1.6968 |
| 1 | 0.5876 | N01 | -1.989E-02 |
| 1 | 0.6563 | N00 | 1.69297 |
| 1 | 0.6563 | N01 | -1.966E-02 |
| 1 | 0.4861 | N00 | 1.70553 |
| 1 | 0.4861 | N01 | -2.003E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.88 | mm | 0.0475 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 27.88 | mm | 0.112 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 49.94 | mm | 0.2 | printed | table of the variable spaces |
| image_1 | paraxial image distance | position 1 | 6.44 | mm | 0.06 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the index of surface 11 as 1.81823. The Abbe number 59.0 and the same lens in all
  other embodiments ask for 1.51823, which is used.
- The table prints the middle focal length as 28.88. The spaces keep the image in place and give
  27.89, so 27.88 is used.
- The conic constant is printed as 1.0000. The formula is a drawing in the text. The surface is so
  weak that the constant hardly matters; it is read as the usual form in which 1 is a sphere.
- The table was read by an AI from the text of the patent and traced before it was taken.
