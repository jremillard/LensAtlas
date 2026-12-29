# Miniature camera lens, 5 elements, 4.041 mm

- lens: US9335516B2/example-3
- source: US9335516B2
- example: Example 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.041
- f_number: 2.5
- half_field_deg: 36.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging device
provided with the same". It has 5 elements and 10 aspheric surfaces. The focal length is 4.041 mm.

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
- Half field: 36.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.24 | air | stop |
| 2 | 1.22739 | 0.6 | 1.544 / 55.9 | element 1, asphere |
| 3 | 16.66942 | 0.08 | air | asphere |
| 4 | -11.11222 | 0.25 | 1.632 / 23.4 | element 2, asphere |
| 5 | 3.37193 | 0.28 | air | asphere |
| 6 | -10.0009 | 0.315 | 1.632 / 23.4 | element 3, asphere |
| 7 | -6.64616 | 0.58 | air | asphere |
| 8 | -1.80097 | 0.423 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.1111 | 0.327 | air | asphere |
| 10 | 9.78928 | 0.479 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.3253 | 0.3 | air | asphere |
| 12 | infinity | 0.25 | 1.517 / 64.2 |  |
| 13 | infinity | 0.531 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -4.3381677 | 2.8123464E-01 | -3.3413343E-02 | -2.9948498E-01 | 8.8512995E-01 | -1.0030084E+00 | 5.1102554E-01 |
| 3 | -21.000009 | 3.0173843E-02 | -5.7066427E-02 | 2.560554E-01 | -3.4546171E-01 | 8.6542672E-02 | 4.2674329E-01 |
| 4 | -19.360256 | 8.8527938E-02 | -2.7557653E-01 | 1.4978768E+00 | -4.0549113E+00 | 5.3757986E+00 | -2.5727448E+00 |
| 5 | 3.1592871 | 3.9010611E-02 | 6.1201812E-01 | -2.5120439E+00 | 6.4735985E+00 | -8.8002747E+00 | 5.4661814E+00 |
| 6 | -21.000009 | -1.087011E-01 | -1.1235219E-01 | 3.8889601E-01 | -1.4973461E+00 | 2.608485E+00 | -2.0180162E+00 |
| 7 | 8.8446774 | -3.0962616E-02 | -1.6409197E-01 | 4.0907835E-01 | -5.7174013E-01 | 3.8571528E-01 | -8.8634714E-02 |
| 8 | 0.8692553 | 3.9554427E-02 | 8.2430378E-02 | -4.9953188E-01 | 6.9566669E-01 | -3.971198E-01 | 8.8929039E-02 |
| 9 | -6.0856043 | -2.0224009E-01 | 2.7940171E-01 | -4.633035E-01 | 4.0050573E-01 | -1.5490879E-01 | 2.2140292E-02 |
| 10 | 9.000009 | -1.004043E-01 | -5.0118459E-03 | 2.1849697E-02 | -7.3116409E-03 | 1.0176325E-03 | -5.3653919E-05 |
| 11 | -9.2715165 | -7.4387761E-02 | 2.759548E-02 | -9.6732991E-03 | 1.8699468E-03 | -1.7511759E-04 | 6.2835899E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.041 | mm | 0.0162 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.996 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
