# Miniature camera lens, 5 elements, 2.88 mm, f/2.46

- lens: US9250420B2/embodiment-4
- source: US9250420B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.88
- f_number: 2.46
- half_field_deg: 44.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing
system, image capturing device and mobile terminal". It has 5 elements and 10 aspheric surfaces. The
focal length is 2.88 mm at f/2.46, with a half field of 44.3 degrees.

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
- Half field: 44.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.147 | air | stop |
| 2 | 1.164 | 0.274 | 1.544 / 55.9 | element 1, asphere |
| 3 | 1.978 | 0.24 | air | asphere |
| 4 | -12.754 | 0.317 | 1.544 / 55.9 | element 2, asphere |
| 5 | -1.837 | 0.031 | air | asphere |
| 6 | 4.263 | 0.23 | 1.64 / 23.3 | element 3, asphere |
| 7 | 2.01 | 0.492 | air | asphere |
| 8 | -0.808 | 0.442 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.703 | 0.03 | air | asphere |
| 10 | 1.892 | 0.576 | 1.64 / 23.3 | element 5, asphere |
| 11 | 1.026 | 0.7 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.305 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.72132 | -1.2348E-02 | 7.2674E-01 | -5.0681E+00 | 1.4368E+01 | -1.6605E+01 | 3.891E-01 | 0 |
| 3 | -0.99337 | 8.1363E-02 | -1.6267E+00 | 1.2E+01 | -5.4253E+01 | 1.1638E+02 | -9.7972E+01 | 0 |
| 4 | -3.6925 | -9.9571E-02 | 9.4187E-01 | -1.3656E+01 | 8.4672E+01 | -2.8735E+02 | 4.9925E+02 | -3.347E+02 |
| 5 | -7.5049 | -1.8577E-01 | 1.7433E-01 | -6.1318E+00 | 3.3792E+01 | -7.7626E+01 | 7.4266E+01 | -1.3451E+01 |
| 6 | -16.514 | -1.6404E-01 | -4.4543E-01 | -3.8892E+00 | 2.5424E+01 | -6.5027E+01 | 8.0159E+01 | -4.2062E+01 |
| 7 | -7.117 | -4.4855E-02 | -1.9403E-01 | -7.7999E-01 | 3.908E+00 | -6.74E+00 | 5.2809E+00 | -1.5639E+00 |
| 8 | -4.1053 | -4.6473E-01 | 7.992E-01 | -5.1797E-02 | -1.6229E+00 | 2.7231E+00 | -1.813E+00 | 4.2913E-01 |
| 9 | -1.7163 | -1.6428E-01 | 3.4259E-01 | -4.8812E-01 | 5.3472E-01 | -1.6593E-01 | -5.9531E-02 | 2.8786E-02 |
| 10 | -25.925 | -1.3699E-02 | -3.7624E-02 | 3.3676E-02 | -1.2732E-02 | 2.5396E-03 | -2.5824E-04 | 1.0299E-05 |
| 11 | -8.2654 | -8.1678E-02 | 4.672E-02 | -2.5102E-02 | 9.0087E-03 | -1.9123E-03 | 2.1647E-04 | -1.0081E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.88 | mm | 0.0115 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.65 | mm | 0.0372 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.9 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.19 | mm | 0.0495 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.01 | mm | 0.0321 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.74 | mm | 0.0379 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
