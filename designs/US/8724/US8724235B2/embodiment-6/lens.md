# Miniature camera lens, 3 elements, 2.04 mm, f/2.6

- lens: US8724235B2/embodiment-6
- source: US8724235B2
- example: Embodiment 6, TABLE-US-00016 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.04
- f_number: 2.6
- half_field_deg: 34.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Photographing lens system". It
has 3 elements and 6 aspheric surfaces. The focal length is 2.04 mm at f/2.6, with a half field of
34.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.81941 | 0.455 | 1.544 / 55.9 | element 1, asphere |
| 2 | -1.53376 | -0.039 | air | asphere |
| 3 | infinity | 0.465 | air | stop |
| 4 | -0.50815 | 0.241 | 1.64 / 23.3 | element 2, asphere |
| 5 | -0.64238 | 0.122 | air | asphere |
| 6 | 2.10841 | 0.606 | 1.535 / 56.3 | element 3, asphere |
| 7 | 1.32582 | 0.3 | air | asphere |
| 8 | infinity | 0.2 | 1.517 / 64.2 |  |
| 9 | infinity | 0.304 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -30.8097 | 1.69734E-01 | -2.56392E+00 | 2.54285E+00 | -4.56298E+00 | 5.85569E+00 | -3.67347E+01 | -2.02295E+01 |
| 2 | -4.98671 | -7.40562E-01 | 4.29937E-01 | -2.74306E+00 | 6.58429E+00 | -4.32259E-03 | -1.46288E-02 | -1.29761E-02 |
| 4 | -3.83132 | -1.51363E+00 | 6.73914E+00 | 3.32041E+01 | -1.8496E+02 | 2.33924E+02 | -4.52759E-03 | -7.38576E-02 |
| 5 | -1.85069 | -3.39189E-02 | 4.69625E-01 | 1.20239E+01 | 2.12351E+01 | -1.7493E+02 | 2.30016E+02 | -6.16864E+01 |
| 6 | -20 | -8.19814E-01 | 1.15616E+00 | -1.01751E+00 | 3.18107E-01 | -5.74732E-02 | -2.21336E-01 | 5.41266E-01 |
| 7 | -7.45959 | -4.35028E-01 | 4.15074E-01 | -3.24821E-01 | 7.1639E-02 | 2.57011E-02 | 3.01274E-03 | -1.4729E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.04 | mm | 0.00816 | printed | TABLE-US-00016 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.61 | mm | 0.0129 | printed | TABLE-US-00016 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -12.69 | mm | 0.102 | printed | TABLE-US-00016 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -9.15 | mm | 0.0732 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
