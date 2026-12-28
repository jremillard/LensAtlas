# Miniature camera lens, 5 elements, 4.38 mm, f/1.89

- lens: US9638894B2/embodiment-4
- source: US9638894B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.38
- f_number: 1.89
- half_field_deg: 37.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing device and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 4.38 mm at f/1.89, with a half field of 37.6 degrees.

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
- Half field: 37.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.45 | air | stop |
| 2 | 1.805 | 0.757 | 1.544 / 55.9 | element 1, asphere |
| 3 | 12.247 | 0.035 | air | asphere |
| 4 | 6.089 | 0.25 | 1.639 / 23.5 | element 2, asphere |
| 5 | 2.409 | 0.324 | air | asphere |
| 6 | 9.971 | 0.654 | 1.544 / 55.9 | element 3, asphere |
| 7 | -13.217 | 0.712 | air | asphere |
| 8 | 7.036 | 0.589 | 1.639 / 23.5 | element 4, asphere |
| 9 | 7.357 | 0.212 | air | asphere |
| 10 | 1.992 | 0.657 | 1.535 / 55.7 | element 5, asphere |
| 11 | 1.364 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.22423 | 9.846E-03 | -4.0405E-02 | 8.8242E-02 | -1.0713E-01 | 6.7307E-02 | -1.737E-02 | 0 |
| 3 | -89.825 | -1.0013E-01 | 3.8204E-01 | -8.3229E-01 | 9.2467E-01 | -4.9423E-01 | 1.0003E-01 | 0 |
| 4 | -63.991 | -1.5689E-01 | 4.6806E-01 | -9.3962E-01 | 1.0238E+00 | -5.4706E-01 | 1.141E-01 | 0 |
| 5 | -23.276 | 7.9003E-02 | -4.0529E-02 | -3.6205E-02 | 1.3757E-01 | -1.2992E-01 | 4.7283E-02 | 0 |
| 6 | -90 | -6.0201E-02 | 4.3068E-02 | -1.3705E-01 | 2.1515E-01 | -1.8237E-01 | 5.8617E-02 | 0 |
| 7 | -43.26 | -2.3126E-02 | -1.4572E-01 | 3.0353E-01 | -3.7541E-01 | 2.7257E-01 | -1.0784E-01 | 1.8249E-02 |
| 8 | -68.947 | 8.4239E-02 | -1.087E-01 | 3.4158E-02 | 3.8462E-03 | -6.6828E-03 | 1.1956E-03 | 0 |
| 9 | -30.724 | 8.6829E-02 | -1.1537E-01 | 5.9411E-02 | -1.7997E-02 | 2.8487E-03 | -1.7735E-04 | 0 |
| 10 | -3.4774 | -1.4455E-01 | 7.1454E-03 | 1.1681E-02 | -3.3188E-03 | 4.0245E-04 | -2.3553E-05 | 5.4021E-07 |
| 11 | -1.3889 | -2.0297E-01 | 8.3516E-02 | -2.684E-02 | 5.8825E-03 | -7.7956E-04 | 5.5493E-05 | -1.6147E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.38 | mm | 0.0175 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.79 | mm | 0.0303 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.41 | mm | 0.0513 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.55 | mm | 0.0844 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 147.13 | mm | 1.18 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -12.73 | mm | 0.102 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
