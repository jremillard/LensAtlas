# Telephoto lens, 3 elements, 4.51 mm, f/4

- lens: US7646553B2/example-4
- source: US7646553B2
- example: Example 4, in text.md
- type: telephoto lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.51
- f_number: 4
- half_field_deg: 3
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Konica Minolta Opto, Inc. from the patent "Imaging optical system". It has 3
elements and 6 aspheric surfaces. The focal length is 4.51 mm at f/4, with a half field of 3
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 0.112 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.879 | 0.897 | 1.6691 / 55.4 | element 1, asphere |
| 2 | 5.181 | 0.224 | air | asphere |
| 3 | infinity | 0.793 | air | stop |
| 4 | -3.445 | 1.347 | 1.5834 / 30.23 | element 2, asphere |
| 5 | -3.371 | 0.1 | air | asphere |
| 6 | 2.137 | 0.6 | 1.53048 / 55.72 | element 3, asphere |
| 7 | 1.323 | 0.5 | air | asphere |
| 8 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 9 | infinity | 0.371684 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.49535321 | 1.5735059E-03 | 1.0387112E-02 | -5.673222E-03 | 4.4033552E-04 |
| 2 | 4.5589316 | -1.1100094E-02 | 1.1264783E-02 | -3.1637528E-02 | 8.3917015E-03 |
| 4 | -0.69013539 | 2.7347717E-03 | -1.7159526E-01 | 9.5641349E-02 | -9.0838576E-02 |
| 5 | 0.2140806 | -9.0149917E-03 | 1.5387141E-03 | -6.1171216E-03 | 1.6391751E-03 |
| 6 | -4.9005771 | -1.3978512E-01 | 3.6893316E-02 | -3.6140114E-03 | 1.1878957E-04 |
| 7 | -4.2824462 | -7.9345867E-02 | 1.3482111E-02 | -1.2844399E-03 | 6.3484118E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.51 | mm | 0.018 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
