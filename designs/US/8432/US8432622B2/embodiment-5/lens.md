# Miniature camera lens, 4 elements, 2.74 mm, f/2.2

- lens: US8432622B2/embodiment-5
- source: US8432622B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.74
- f_number: 2.2
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system".
It has 4 elements and 8 aspheric surfaces. The focal length is 2.74 mm at f/2.2, with a half field
of 38 degrees.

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
- Half field: 38.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.64445 | 1.005 | 1.53 / 55.8 | element 1, asphere |
| 2 | 1.96715 | 3.719 | air | asphere |
| 3 | infinity | 0.158 | air | stop |
| 4 | -2.81768 | 1.2 | 1.53 / 55.8 | element 2, asphere |
| 5 | -0.95766 | 0.15 | air | asphere |
| 6 | 4.7826 | 0.5 | 1.633 / 23.4 | element 3, asphere |
| 7 | 1.30832 | 0.496 | air | asphere |
| 8 | -3.7037 | 1.456 | 1.53 / 55.8 | element 4, asphere |
| 9 | -1.26085 | 1.3 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.892 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.60255 | -8.00537E-04 | -2.47387E-03 | 3.21218E-04 | -1.21468E-05 |
| 2 | -0.602771 | -7.96201E-03 | -6.97705E-03 | 1.58009E-03 | -1.0821E-04 |
| 4 | 2.05649 | -8.32685E-02 | -1.10373E-02 | -5.48688E-02 | 4.6594E-02 |
| 5 | -2.43994 | -1.26999E-01 | 5.00147E-02 | -3.26737E-02 | 1.22631E-02 |
| 6 | -1 | -1.60354E-01 | 5.36818E-02 | 3.86557E-04 | -2.6148E-03 |
| 7 | -5.0652 | -6.13151E-02 | 2.13206E-02 | -5.46537E-03 | 3.07192E-05 |
| 8 | -13.726 | 7.72693E-02 | -1.8687E-02 | 2.06724E-04 | 1.57797E-04 |
| 9 | -0.775465 | 3.6648E-02 | -6.59755E-03 | 3.08948E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.74 | mm | 0.011 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -29.82 | mm | 0.239 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.24 | mm | 0.0179 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.01 | mm | 0.0241 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.99 | mm | 0.0239 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
