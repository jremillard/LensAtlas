# Miniature camera lens, 4 elements, 3.84 mm, f/2.32

- lens: US9667847B2/embodiment-1
- source: US9667847B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.84
- f_number: 2.32
- half_field_deg: 17.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, imaging device and electronic device". It has 4 elements and 8 aspheric surfaces. The
focal length is 3.84 mm at f/2.32, with a half field of 17.7 degrees.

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
- Half field: 17.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.302 | air | stop |
| 2 | 1.163 | 0.644 | 1.514 / 56.8 | element 1, asphere |
| 3 | -5.934 | 0.05 | air | asphere |
| 4 | 4.359 | 0.331 | 1.65 / 21.5 | element 2, asphere |
| 5 | 1.31 | 1.102 | air | asphere |
| 6 | -6.264 | 0.521 | 1.65 / 21.5 | element 3, asphere |
| 7 | -2.224 | 0.123 | air | asphere |
| 8 | -0.96 | 0.382 | 1.514 / 56.8 | element 4, asphere |
| 9 | -2.466 | 0.3 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 0.119 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -2.3528 | 1.6123E-01 | 2.1175E-04 | -1.8619E-01 | 3.4044E-01 | -2.3688E-01 | -1.0394E-01 |
| 3 | 18.897 | -3.9801E-03 | 1.8424E-01 | -6.551E-01 | 1.0589E+00 | -1.1615E+00 | 5.1454E-01 |
| 4 | -50 | -4.6769E-02 | 2.5042E-01 | -4.6205E-01 | 4.1566E-01 | -6.4786E-02 | 1.4934E-02 |
| 5 | -0.44938 | -5.0144E-02 | 1.0705E-01 | 1.8165E+00 | -8.4125E+00 | 1.899E+01 | -1.5029E+01 |
| 6 | 16.167 | -2.8189E-01 | -2.7193E-02 | -4.0635E-01 | -1.0824E-01 | -3.8909E-01 | 7.9982E-01 |
| 7 | 0.92113 | -1.1466E-01 | 6.2295E-01 | -2.8704E+00 | 5.4758E+00 | -5.3546E+00 | 2.1319E+00 |
| 8 | -0.17795 | 6.1855E-01 | -5.1667E-01 | -8.5501E-01 | 3.648E+00 | -4.3942E+00 | 1.8837E+00 |
| 9 | -48.785 | 8.3284E-02 | -3.8602E-01 | 4.2455E-01 | -2.1659E-01 | 1.8336E-02 | 9.4135E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.84 | mm | 0.0154 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.95 | mm | 0.0156 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.01 | mm | 0.0241 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.05 | mm | 0.0404 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.35 | mm | 0.0268 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
