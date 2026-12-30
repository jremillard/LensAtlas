# Miniature camera lens, 7 elements, 3.95 mm, f/1.58

- lens: US11002943B2/example-5
- source: US11002943B2
- example: Example 5, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.95
- f_number: 1.58
- half_field_deg: 38.73
- wavelength_um: 0.5461
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 7 elements and 14 aspheric surfaces. The focal length is 3.95 mm at f/1.58, with a
half field of 38.73 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is that of the d
  line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.735 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.951165 | 0.448752 | 1.546 / 56.114 | element 1, asphere |
| 2 | 3.115162 | 0.125992 | air | asphere |
| 3 | 2.868611 | 0.575289 | 1.546 / 56.114 | element 2, asphere |
| 4 | -12.9825 | 0.018563 | air | asphere |
| 5 | 4.506414 | 0.185629 | 1.679 / 19.236 | element 3, stop, asphere |
| 6 | 2.196855 | 0.519693 | air | asphere |
| 7 | -2108.87 | 0.279556 | 1.679 / 19.236 | element 4, asphere |
| 8 | -6755.44 | 0.171507 | air | asphere |
| 9 | 3.113522 | 0.273438 | 1.546 / 56.114 | element 5, asphere |
| 10 | 3.267187 | 0.241671 | air | asphere |
| 11 | 3.22281 | 0.364954 | 1.679 / 19.236 | element 6, asphere |
| 12 | 2.538835 | 0.143764 | air | asphere |
| 13 | 1.445077 | 0.51219 | 1.537 / 53.955 | element 7, asphere |
| 14 | 1.27 | 0.250094 | air | asphere |
| 15 | infinity | 0.11 | 1.5187 / 64.1664 |  |
| 16 | infinity | 0.597851 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -7.5279 | 8.57E-02 | -1.05E-01 | 5.28E-02 | -2.56E-02 | -2.21E-02 | 3.79E-02 | -1.66E-02 |
| 2 | -19.893 | -1.42E-02 | -1.337E-01 | 6.82E-02 | 6.21E-02 | -7.83E-02 | 3.06E-02 | -3.1E-03 |
| 3 | -0.0142 | -4.49E-02 | -4.18E-02 | -1.47E-02 | 1.136E-01 | 1.2E-02 | -1.333E-01 | 8.92E-02 |
| 4 | 0 | 2.81E-02 | -1.89E-01 | 2.76E-01 | -8.08E-02 | -2.297E-01 | 2.908E-01 | -1.382E-01 |
| 5 | -6.2325 | -7.63E-02 | -5.4E-03 | -7.95E-02 | 6.054E-01 | -1.1875E+00 | 1.107E+00 | -5.047E-01 |
| 6 | 0.4782 | -1.15E-01 | 1.396E-01 | -2.676E-01 | 5.637E-01 | -7.991E-01 | 6.898E-01 | -3.25E-01 |
| 7 | 0 | -1.88E-02 | -7.72E-02 | 7.17E-02 | 1.84E-02 | -8.1E-02 | 2.25E-02 | 2.77E-02 |
| 8 | 0 | -1.27E-02 | -1.356E-01 | 8.37E-02 | 7.81E-02 | -1.502E-01 | 8.47E-02 | -1.63E-02 |
| 9 | -49.08 | 1.815E-01 | -3.205E-01 | 2.837E-01 | -2.161E-01 | 1.317E-01 | -5.95E-02 | 1.58E-02 |
| 10 | -5.4303 | -2.05E-02 | 2.5E-02 | -1.003E-01 | 1.046E-01 | -6.24E-02 | 2.22E-02 | -4.3E-03 |
| 11 | -1.136 | 3.14E-02 | -2.615E-01 | 3.261E-01 | -2.695E-01 | 1.33E-01 | -3.69E-02 | 5.3E-03 |
| 12 | 0.0272 | -1.293E-01 | 2.41E-02 | 5E-05 | -1.23E-02 | 8.5E-03 | -2.4E-03 | 3E-04 |
| 13 | -0.8 | -5.247E-01 | 2.994E-01 | -1.227E-01 | 4.14E-02 | -1.08E-02 | 2E-03 | -2E-04 |
| 14 | -1.3207 | -3.666E-01 | 2.425E-01 | -1.248E-01 | 4.68E-02 | -1.21E-02 | 2E-03 | -2E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 2.3E-03 | 0 |
| 2 | -6E-04 | 0 |
| 3 | -1.93E-02 | 0 |
| 4 | 2.4E-02 | 0 |
| 5 | 9.12E-02 | 0 |
| 6 | 6.82E-02 | 0 |
| 7 | -1.39E-02 | 0 |
| 8 | 0 | 0 |
| 9 | -1.7E-03 | 0 |
| 10 | 3E-04 | 0 |
| 11 | -3E-04 | 0 |
| 12 | -2E-05 | 0 |
| 13 | 2E-05 | -4E-07 |
| 14 | 1E-05 | -3E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.95 | mm | 0.0158 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 8.409 | mm | 0.0673 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.355 | mm | 0.0348 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.52 | mm | 0.0522 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4512.292 | mm | 36.1 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 74.369 | mm | 0.595 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -22.452 | mm | 0.18 | printed | TABLE-US-00009 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 1842.731 | mm | 14.7 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.735 deg | 3.25 | mm | 0.065 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, conic constants, stop.
- **Doubtful value** `f_element7` (calculated 882.433): printed 1842.731, table gives 882; R14 is
  printed only as 1.27E+00, and within that rounding this near-afocal element takes any value around
  the printed one.
- **Doubtful value** `ih` (no ray gets through): printed IMG HT 3.250; no ray reaches this field,
  most likely because the aspheric coefficients are printed with few digits.
- The focus on the axis is not sharp with the printed numbers and F-number. The aspheric terms are
  printed with few digits, and rounding alone can cause this.
- Index: the patent does not say for which light it is. 3 of the 4 materials are known glasses and
  plastics that have this index at the e line (546.1 nm), none at the d line: 1.5187 is the glass
  with 1.51680 at the d line.
