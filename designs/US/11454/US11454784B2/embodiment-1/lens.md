# Miniature camera lens, 4 elements, 2.56 mm, f/2.06

- lens: US11454784B2/embodiment-1
- source: US11454784B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.56
- f_number: 2.06
- half_field_deg: 41.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 4 elements and 8 aspheric surfaces. The focal length is 2.56 mm at f/2.06, with a half field of
41.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.17 | air | stop in the patent, stop |
| 2 | 1.062 | 0.449 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 3.029 | 0.285 | air | 2 in the patent, asphere |
| 4 | -5.964 | 0.232 | 1.661 / 20.53 | 3 in the patent, element 2, asphere |
| 5 | -106.385 | 0.14 | air | 4 in the patent, asphere |
| 6 | -2.043 | 0.453 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | -0.981 | 0.379 | air | 6 in the patent, asphere |
| 8 | 1.284 | 0.308 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | 0.686 | 0.498 | air | 8 in the patent, asphere |
| 10 | infinity | 0.11 | 1.5168 / 64.17 | 9 in the patent |
| 11 | infinity | 0.294 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -7.9461 | 7.854E-01 | -1.3971E+00 | 1.7221E+00 | 5.6911E+00 | -3.4655E+01 | 7.3425E+01 | -6.1863E+01 |
| 3 | 6.46 | -7.0205E-02 | -3.3203E-01 | 1.6866E+00 | -1.4256E+01 | 4.761E+01 | -8.3749E+01 | 5.0389E+01 |
| 4 | 73.396 | -4.8255E-01 | 2.421E-01 | -6.8479E+00 | 3.8148E+01 | -1.3596E+02 | 2.7557E+02 | -2.2391E+02 |
| 5 | -349.98 | -1.8818E-01 | -4.6969E-01 | 3.2073E+00 | -1.4984E+01 | 3.8529E+01 | -4.7019E+01 | 2.5437E+01 |
| 6 | -2.081 | 1.0558E-01 | -9.6656E-01 | 6.8868E+00 | -2.0854E+01 | 3.3888E+01 | -2.8692E+01 | 9.8379E+00 |
| 7 | -0.68454 | -2.408E-01 | 1.4342E+00 | -4.4039E+00 | 1.0248E+01 | -1.2116E+01 | 6.7669E+00 | -1.4477E+00 |
| 8 | -15.426 | -7.5518E-01 | 9.4451E-01 | -7.3073E-01 | 3.6154E-01 | -1.0655E-01 | 1.6814E-02 | -1.0832E-03 |
| 9 | -5.2513 | -3.9139E-01 | 4.0458E-01 | -2.8943E-01 | 1.3161E-01 | -3.6792E-02 | 5.5507E-03 | -3.2984E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.56 | mm | 0.0102 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.4 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
