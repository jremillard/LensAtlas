# Miniature camera lens, 3 elements, 2.1 mm, f/2.27

- lens: US10422931B2/embodiment-1
- source: US10422931B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.1
- f_number: 2.27
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens
assembly, imaging apparatus and electronic device". It has 3 elements and 6 aspheric surfaces. The
focal length is 2.1 mm at f/2.27, with a half field of 40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 900 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.078 | air | stop |
| 2 | 0.969 | 0.406 | 1.544 / 55.9 | element 1, asphere |
| 3 | -167.316 | 0.229 | air | asphere |
| 4 | -0.78 | 0.227 | 1.639 / 23.5 | element 2, asphere |
| 5 | -1.066 | 0.374 | air | asphere |
| 6 | 1.396 | 0.62 | 1.544 / 55.9 | element 3, asphere |
| 7 | 1.102 | 0.276 | air | asphere |
| 8 | infinity | 0.21 | 1.517 / 64.2 |  |
| 9 | infinity | 0.323 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -9.1028 | 8.3392E-01 | 1.9691E-01 | -2.1077E+01 | 4.2214E+01 | 2.054E+02 | -7.9441E+02 | 0 |
| 3 | 90 | -6.0359E-01 | -1.5656E+00 | -7.0711E+00 | 5.1671E+01 | -9.4328E+01 | -1.9406E+01 | 0 |
| 4 | 0.088878 | -1.1915E+00 | 2.6178E+00 | 1.5845E+01 | 7.7122E+01 | -5.7258E+02 | 8.1201E+02 | 0 |
| 5 | -6.233 | -1.6556E+00 | 5.6157E+00 | 2.9542E+00 | -5.4672E+01 | 4.246E+02 | -1.2395E+03 | 1.1644E+03 |
| 6 | -19.346 | -6.2824E-01 | 8.5107E-01 | -1.0146E+00 | 1.3831E+00 | -1.5704E+00 | 9.8206E-01 | -2.3734E-01 |
| 7 | -6.5948 | -3.7701E-01 | 3.8514E-01 | -3.0104E-01 | 1.3138E-01 | -2.2044E-02 | -4.7008E-03 | 1.5685E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.77 | mm | 0.0142 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.6 | mm | 0.0528 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -37.61 | mm | 0.301 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: distance to the image,
  object distance.
- Mode 1 (object at 900 mm). The focus tunable component (CTt 0.273 mm, ft -1296.56 mm, in front of
  the stop) is not in Table 1A and is left out.
