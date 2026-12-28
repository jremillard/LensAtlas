# Miniature camera lens, 6 elements, 6.4 mm, f/2.9

- lens: US9488808B1/embodiment-5
- source: US9488808B1
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.4
- f_number: 2.9
- half_field_deg: 22.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens system,
image capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 6.4 mm at f/2.9, with a half field of 22.3 degrees.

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
- Half field: 22.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.399 | air | stop |
| 2 | 1.663 | 0.858 | 1.544 / 55.9 | element 1, asphere |
| 3 | -20.891 | 0.038 | air | asphere |
| 4 | -286.093 | 0.33 | 1.634 / 23.8 | element 2, asphere |
| 5 | 3.146 | 0.258 | air | asphere |
| 6 | 11.876 | 0.684 | 1.64 / 23.3 | element 3, asphere |
| 7 | 29.035 | 0.175 | air | asphere |
| 8 | -8.061 | 0.363 | 1.535 / 55.7 | element 4, asphere |
| 9 | 25.75 | 0.34 | air | asphere |
| 10 | -20.08 | 0.888 | 1.535 / 55.7 | element 5, asphere |
| 11 | -81.566 | 1.295 | air | asphere |
| 12 | -2.191 | 0.574 | 1.535 / 55.7 | element 6, asphere |
| 13 | -1.981 | 0.2 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.211 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -5.9045 | 1.546E-01 | -9.4454E-02 | 6.4904E-02 | -2.7069E-02 | 4.7009E-03 | -6.3844E-04 | 0 |
| 3 | -44.218 | -1.0747E-01 | 3.5106E-01 | -5.1795E-01 | 3.9677E-01 | -1.5932E-01 | 2.5324E-02 | 0 |
| 4 | -90 | -1.5866E-01 | 5.2869E-01 | -7.601E-01 | 6.1085E-01 | -2.6379E-01 | 4.5452E-02 | 0 |
| 5 | 7.7142 | -1.7228E-01 | 3.6196E-01 | -3.723E-01 | 2.2842E-01 | 8.9464E-02 | -1.458E-01 | 0 |
| 6 | 90 | -1.5535E-01 | 2.0296E-01 | -2.1467E-02 | 1.7138E-02 | -1.8339E-03 | -2.1839E-02 | 0 |
| 7 | 44.987 | -1.6783E-01 | 3.2392E-01 | -1.4857E-01 | -5.8141E-02 | 2.4198E-01 | -1.2917E-01 | 0 |
| 8 | -17.079 | -1.8348E-01 | 4.9498E-01 | -5.5496E-01 | 2.8088E-01 | 3.4737E-02 | -5.4281E-02 | 0 |
| 9 | 78.141 | -1.3526E-01 | 4.0617E-01 | -5.6188E-01 | 3.9907E-01 | -1.5382E-01 | 2.4929E-02 | 0 |
| 10 | -90 | -2.1676E-01 | 1.692E-01 | -1.0106E-01 | 2.1522E-02 | -5.0748E-03 | -6.6389E-04 | 0 |
| 11 | -90 | -1.1288E-01 | 7.7021E-02 | -5.5088E-02 | 3.4946E-02 | -1.4933E-02 | 3.5282E-03 | -3.541E-04 |
| 12 | 0.094284 | -8.6239E-02 | 1.0171E-01 | -6.0652E-02 | 1.9136E-02 | -2.9651E-03 | 1.9584E-04 | -8.1719E-07 |
| 13 | -8.8964 | -1.2045E-01 | 8.7791E-02 | -4.0871E-02 | 9.7521E-03 | -1.1901E-03 | 4.9101E-05 | 2.4935E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.4 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.87 | mm | 0.023 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.91 | mm | 0.0393 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 30.93 | mm | 0.247 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -11.43 | mm | 0.0914 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -50.04 | mm | 0.4 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 19.78 | mm | 0.158 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
