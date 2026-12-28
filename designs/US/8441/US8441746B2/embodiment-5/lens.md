# Wide-angle lens, 6 elements, 0.97 mm, f/2.1

- lens: US8441746B2/embodiment-5
- source: US8441746B2
- example: Embodiment 5, TABLE-US-00013 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.97
- f_number: 2.1
- half_field_deg: 90.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Wide angle photographic lens
assembly". It has 6 elements and 10 aspheric surfaces. The focal length is 0.97 mm at f/2.1, with a
half field of 90.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 90.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.958 | 1.17 | 1.804 / 46.6 | element 1 |
| 2 | 2.638 | 1.933 | air |  |
| 3 | -5.2304 | 3.349 | 1.633 / 23.4 | element 2, asphere |
| 4 | -2.30201 | 0.161 | air | asphere |
| 5 | infinity | 0.129 | air | stop |
| 6 | -1.25437 | 0.45 | 1.53 / 55.8 | element 3, asphere |
| 7 | -9.8235 | 0.1 | air | asphere |
| 8 | 1.35226 | 1.269 | 1.53 / 55.8 | element 4, asphere |
| 9 | -0.82452 | 0.166 | air | asphere |
| 10 | -0.69618 | 0.367 | 1.633 / 23.4 | element 5, asphere |
| 11 | 14.2136 | 0.1 | air | asphere |
| 12 | 5.2461 | 1.859 | 1.544 / 55.9 | element 6, asphere |
| 13 | -0.95445 | 0.506 | air | asphere |
| 14 | infinity | 0.2 | 1.516 / 64.1 |  |
| 15 | infinity | 0.372 | air |  |
| 16 | infinity | 0.3 | 1.516 / 64.1 |  |
| 17 | infinity | 0.219 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -80 | -1.3088E-02 | 1.74284E-03 | -5.60568E-05 | -2.44493E-06 | 2.33217E-19 |
| 4 | -22.4775 | -5.34903E-02 | 1.36078E-01 | -1.26551E-01 | 4.79505E-02 | 2.33965E-19 |
| 6 | -10.9158 | 2.20476E-02 | -2.72723E-02 | 2.13114E-01 | -5.70982E-01 | 2.33965E-19 |
| 7 | -78.0387 | -1.01996E-01 | -2.4991E-04 | -6.20836E-02 | 2.13204E-02 | 2.33965E-19 |
| 8 | -7.57097 | -3.44609E-02 | -1.48739E-02 | -2.49418E-02 | -1.78498E-02 | 2.33965E-19 |
| 9 | -2.94387 | 1.53297E-03 | -2.94583E-02 | -4.12885E-03 | -4.03114E-03 | 2.33965E-19 |
| 10 | -2.32809 | 1.8218E-02 | 6.2664E-04 | -2.51547E-03 | 9.65246E-04 | 2.33965E-19 |
| 11 | 58.8958 | 7.2794E-03 | 3.06996E-03 | -1.83382E-03 | -4.41455E-04 | 0 |
| 12 | 0.761182 | -5.47247E-04 | -6.81946E-03 | 3.36934E-03 | -5.74345E-04 | 0 |
| 13 | -1.86996 | 1.42503E-02 | 2.03207E-03 | -2.42929E-03 | 5.71262E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.97 | mm | 0.006 | printed | TABLE-US-00013 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.81 | mm | 0.0385 | printed | TABLE-US-00013 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.5 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.76 | mm | 0.0221 | printed | TABLE-US-00013 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.21 | mm | 0.00968 | printed | TABLE-US-00013 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.04 | mm | 0.00832 | printed | TABLE-US-00013 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 1.66 | mm | 0.0133 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field.
