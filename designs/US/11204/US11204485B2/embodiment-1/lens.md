# Miniature camera lens, 6 elements, 3.94 mm, f/2

- lens: US11204485B2/embodiment-1
- source: US11204485B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.94
- f_number: 2
- half_field_deg: 37.92
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.94 mm at f/2, with a half field of
37.92 degrees.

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
- Half field: 37.92 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.381 | air | stop in the patent, stop |
| 2 | 1.571 | 0.485 | 1.5462 / 55.95 | 1 in the patent, element 1, asphere |
| 3 | 1.847 | 0.07 | air | 2 in the patent, asphere |
| 4 | 1.468 | 0.256 | 1.669 / 20.41 | 3 in the patent, element 2, asphere |
| 5 | 1.355 | 0.188 | air | 4 in the patent, asphere |
| 6 | 4.438 | 0.458 | 1.5462 / 55.95 | 5 in the patent, element 3, asphere |
| 7 | 4.272 | 0.021 | air | 6 in the patent, asphere |
| 8 | 3.451 | 0.327 | 1.5697 / 37.71 | 7 in the patent, element 4, asphere |
| 9 | -19.837 | 0.521 | air | 8 in the patent, asphere |
| 10 | 14.83 | 0.3 | 1.5462 / 55.95 | 9 in the patent, element 5, asphere |
| 11 | -4.38 | 0.886 | air | 10 in the patent, asphere |
| 12 | -3.551 | 0.377 | 1.5464 / 56.04 | 11 in the patent, element 6, asphere |
| 13 | 3.347 | 0.35 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5187 / 64.17 | 13 in the patent |
| 15 | infinity | 0.186 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.62585 | -1.0412E-02 | 3.1247E-02 | -1.4718E-01 | 3.075E-01 | -2.9674E-01 | 1.7117E-01 | -3.6898E-02 |
| 3 | -20.719 | -7.5328E-02 | 3.4967E-01 | -4.7021E-01 | 5.5719E-01 | -1.0409E-01 | 4.0508E-01 | -5.4542E-01 |
| 4 | -5.8459 | -3.9339E-01 | 7.0653E-01 | -6.3646E-01 | 3.1027E-01 | 1.9568E-01 | -2.56E-02 | -3.3667E-01 |
| 5 | -3.4241 | -1.5647E-01 | 4.0635E-01 | -4.8483E-01 | 8.3462E-01 | -1.1626E+00 | 9.0747E-01 | -4.3447E-01 |
| 6 | 10.409 | -2.0078E-02 | -2.7486E-02 | 4.7697E-01 | -1.2531E+00 | 1.4279E+00 | -6.9993E-01 | 2.1907E-02 |
| 7 | -162.34 | -4.175E-01 | 4.8202E-02 | 1.7123E+00 | -3.1643E+00 | 2.4406E+00 | -9.4938E-01 | 1.7746E-01 |
| 8 | -31.546 | -7.2334E-01 | 7.8885E-01 | -1.1378E-01 | 4.0159E-01 | -1.7806E+00 | 1.9575E+00 | -6.735E-01 |
| 9 | -709.5 | -2.5226E-01 | 6.5651E-02 | 3.4301E-01 | -5.4743E-01 | 3.3455E-01 | -2.3075E-02 | -9.5618E-03 |
| 10 | -6498.6 | -3.3274E-02 | -1.3173E-01 | -5.6676E-02 | 2.9428E-01 | -3.0722E-01 | 1.328E-01 | -1.9045E-02 |
| 11 | -34.926 | -8.27E-02 | -1.1409E-02 | -7.9886E-02 | 1.2829E-01 | -7.5758E-02 | 1.7282E-02 | -7.3581E-04 |
| 12 | 1.7146 | -3.1698E-01 | 1.24E-01 | 3.337E-03 | -1.4811E-02 | 3.9412E-03 | -5.2606E-04 | -4.3035E-05 |
| 13 | -68.131 | -2.1199E-01 | 1.2878E-01 | -5.3721E-02 | 1.5206E-02 | -2.7243E-03 | 2.5771E-04 | -9.0118E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.94 | mm | 0.0158 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.92 deg | 3.11 | mm | 0.0622 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- Index: the patent says that the index is at the d line, but 4 of the 5 materials are known glasses
  or plastics that have this index for green light (546 to 555 nm), and none fits the d line. For
  example, 1.5187 is the glass or plastic with 1.51680 at the d line. So the line named in the
  patent is probably wrong. It is kept here as printed.
