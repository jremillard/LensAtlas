# Miniature camera lens, 4 elements, 3.826 mm, f/2.41

- lens: US9507122B2/example-6
- source: US9507122B2
- example: Example 6, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.826
- f_number: 2.41
- half_field_deg: 36.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 3.826 mm at f/2.41, with a half field of 36.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: the table with C2, C4 gives the added path difference C2 r² + C4 r⁴ + … in
  mm, with r in mm, at the design wavelength of 520 nm, first order. At another wavelength λ the path
  is that times λ / 520 nm. A negative C2 focuses. The patent numbers the terms B1 to B7.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.519 | 0.76 | 1.5346 / 56.16 | element 1, stop, asphere |
| 2 | -5.238 | 0.05 | air | asphere |
| 3 | -5.422 | 0.28 | 1.6142 / 25.58 | element 2, asphere |
| 4 | 4.298 | 0.684 | air | asphere, diffractive |
| 5 | -1.951 | 0.989 | 1.5441 / 55.98 | element 3, asphere |
| 6 | -0.759 | 0.049 | air | asphere |
| 7 | -31 | 0.554 | 1.5346 / 56.16 | element 4, asphere, diffractive |
| 8 | 0.94 | 0.5 | air | asphere |
| 9 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 10 | infinity | 0.594 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -6.574 | 2.211E-01 | -2.216E-01 | 2.316E-01 | -1.825E-01 | 0 | 0 | 0 |
| 2 | 0 | 1.546E-01 | -4.913E-01 | 2.510E-01 | 0 | 0 | 0 | 0 |
| 3 | 0 | 2.845E-01 | -5.715E-01 | 2.198E-01 | 1.635E-01 | 0 | 0 | 0 |
| 4 | 20.5 | 1.378E-01 | -9.332E-02 | -1.667E-01 | 2.991E-01 | -1.334E-01 | 0 | 0 |
| 5 | 3.602 | 3.494E-03 | -1.401E-01 | 4.161E-01 | -1.028E+00 | 1.350E+00 | -9.203E-01 | 2.350E-01 |
| 6 | -3.788 | -2.333E-01 | 1.801E-01 | -1.477E-01 | 5.789E-02 | -1.913E-02 | 8.051E-03 | -2.683E-03 |
| 7 | 0 | -6.317E-02 | 1.886E-02 | -1.204E-03 | -1.462E-04 | 0 | 0 | 0 |
| 8 | -7.575 | -8.163E-02 | 3.946E-02 | -1.618E-02 | 4.347E-03 | -7.514E-04 | 7.608E-05 | -3.472E-06 |

Diffractive surfaces:

| surface | C2 | C4 | C6 | C8 | C10 | C12 | C14 |
|---|---|---|---|---|---|---|---|
| 4 | -3.523E-03 | 8.585E-03 | -1.334E-02 | -8.584E-03 | 4.092E-02 | -4.421E-03 | -3.885E-02 |
| 7 | -2.315E-03 | 2.448E-03 | -1.019E-03 | 8.989E-05 | 2.086E-05 | 8.988E-07 | -1.010E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.826 | mm | 0.0153 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The diffractive surface has power. A calculation that leaves it out gives other values for `f`.
