# Miniature camera lens, 5 elements, 1.9 mm, f/2.35

- lens: US8780460B2/embodiment-7
- source: US8780460B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.9
- f_number: 2.35
- half_field_deg: 39.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens system". It has
5 elements and 10 aspheric surfaces. The focal length is 1.9 mm at f/2.35, with a half field of 39.2
degrees.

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
- Half field: 39.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.051 | air | stop |
| 2 | 1.136 | 0.275 | 1.535 / 55.7 | element 1, asphere |
| 3 | 2.353 | 0.09 | air | asphere |
| 4 | 1.192 | 0.173 | 1.634 / 23.8 | element 2, asphere |
| 5 | 1.151 | 0.146 | air | asphere |
| 6 | -6.452 | 0.506 | 1.535 / 55.7 | element 3, asphere |
| 7 | -0.519 | 0.07 | air | asphere |
| 8 | -0.407 | 0.26 | 1.634 / 23.8 | element 4, asphere |
| 9 | -0.63 | 0.035 | air | asphere |
| 10 | 0.945 | 0.34 | 1.535 / 55.7 | element 5, asphere |
| 11 | 0.514 | 0.4 | air | asphere |
| 12 | infinity | 0.1 | 1.517 / 64.2 |  |
| 13 | infinity | 0.305 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.072538 | -7.043E-02 | 6.2522E-01 | -5.6964E+00 | 1.653E+01 | -3.9358E+01 | -3.3652E+00 | 0 |
| 3 | -29.115 | -8.2254E-01 | 7.0715E-01 | -4.1985E+00 | -9.8326E+00 | -5.9881E+00 | -1.0997E+01 | 0 |
| 4 | -4.0355 | -1.4653E+00 | -1.5953E+00 | -2.5232E+00 | 1.073E+01 | -8.8228E+01 | -1.7784E+01 | 0 |
| 5 | -2.734 | -7.1558E-01 | -2.5158E+00 | 5.2723E+00 | 7.7263E+00 | -6.3109E+01 | 3.3553E+01 | 1.2556E+02 |
| 6 | -21.78 | -2.6246E-01 | -1.5957E+00 | 4.2907E+00 | -7.5131E+00 | 1.1683E+01 | 5.6101E+01 | -9.7455E+01 |
| 7 | -1.331 | 2.4214E-01 | -9.4477E-01 | 2.0795E+00 | -5.9593E+00 | 5.8606E+00 | 1.1484E+01 | 8.0803E+00 |
| 8 | -2.6656 | 3.7238E-01 | 1.4517E-01 | 3.2541E+00 | -1.9746E+01 | 3.9544E+01 | -3.4195E+01 | 4.5428E+00 |
| 9 | -4.3313 | -5.5351E-02 | 1.8656E+00 | -5.0195E+00 | 8.7785E+00 | -8.7128E+00 | 3.442E+00 | -3.6948E-02 |
| 10 | -3.4998 | -1.5893E+00 | 4.0076E+00 | -7.9985E+00 | 1.0974E+01 | -8.9124E+00 | 3.8645E+00 | -6.9725E-01 |
| 11 | -4.0896 | -6.3671E-01 | 1.2313E+00 | -1.9497E+00 | 2.0349E+00 | -1.3194E+00 | 4.7646E-01 | -7.2472E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.9 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.81 | mm | 0.0305 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 81.7 | mm | 0.654 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.02 | mm | 0.00816 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.3 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.9 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element2` (calculated 82.834): very weak meniscus element, rounded radii and
  thickness (table 82.8, printed 81.7).
