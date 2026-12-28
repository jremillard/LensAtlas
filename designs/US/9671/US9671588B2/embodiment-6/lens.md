# Miniature camera lens, 6 elements, 4.03 mm, f/2.15

- lens: US9671588B2/embodiment-6
- source: US9671588B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.03
- f_number: 2.15
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly, image capturing device and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 4.03 mm at f/2.15, with a half field of 37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.7 | 0.335 | 1.544 / 55.9 | element 1, asphere |
| 2 | 1.865 | 0.303 | air | asphere |
| 3 | infinity | -0.047 | air | stop |
| 4 | 1.901 | 0.534 | 1.544 / 55.9 | element 2, asphere |
| 5 | -8.295 | 0.05 | air | asphere |
| 6 | 102.239 | 0.265 | 1.639 / 23.5 | element 3, asphere |
| 7 | 2.492 | 0.403 | air | asphere |
| 8 | 4.782 | 0.333 | 1.639 / 23.5 | element 4, asphere |
| 9 | 6.004 | 0.314 | air | asphere |
| 10 | -3.233 | 0.678 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.866 | 0.05 | air | asphere |
| 12 | -8.125 | 0.611 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.199 | 0.75 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.311 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.32057 | -2.6126E-02 | -6.0019E-03 | -1.2882E-02 | 6.7825E-03 | -3.932E-03 | 0 |
| 2 | -0.58285 | -5.5272E-02 | -3.1834E-02 | 3.179E-03 | 0 | 0 | 0 |
| 4 | -4.5187 | 4.9583E-02 | -4.9241E-02 | -1.8385E-02 | 1.646E-02 | 0 | 0 |
| 5 | -90 | 9.0479E-02 | -3.0985E-01 | 3.301E-01 | -1.3335E-01 | 0 | 0 |
| 6 | -90 | 9.217E-02 | -3.0386E-01 | 3.9526E-01 | -1.7932E-01 | 5.2719E-03 | 0 |
| 7 | 2.9881 | -2.3305E-02 | -4.1487E-02 | 6.9733E-02 | -4.0368E-02 | -1.1145E-03 | 0 |
| 8 | 11.94 | -7.143E-02 | -8.5848E-03 | -1.5609E-02 | -3.1221E-03 | 4.7077E-04 | 0 |
| 9 | -20.465 | -5.6625E-02 | 3.2675E-02 | -5.625E-02 | 3.9067E-02 | -1.734E-02 | 3.545E-03 |
| 10 | -1.6368 | -1.077E-01 | -1.3003E-02 | 1.7688E-01 | -1.3908E-01 | 4.3536E-02 | -5.1505E-03 |
| 11 | -2.5106 | 2.4797E-02 | -1.9988E-01 | 2.7655E-01 | -1.423E-01 | 3.2856E-02 | -2.8977E-03 |
| 12 | 9.2904 | -1.4956E-02 | 3.9582E-02 | -2.2307E-02 | 5.6135E-03 | -6.5853E-04 | 3.0064E-05 |
| 13 | -8.8205 | -5.4797E-02 | 2.276E-02 | -7.0516E-03 | 1.2827E-03 | -1.4239E-04 | 7.2813E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.03 | mm | 0.0161 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 20.58 | mm | 0.165 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.9 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 33.21 | mm | 0.266 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.98 | mm | 0.0158 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.88 | mm | 0.015 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
