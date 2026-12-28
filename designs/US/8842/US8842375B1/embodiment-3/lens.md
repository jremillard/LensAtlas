# Miniature camera lens, 5 elements, 3.64 mm, f/2.05

- lens: US8842375B1/embodiment-3
- source: US8842375B1
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.64
- f_number: 2.05
- half_field_deg: 40.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing system". It
has 5 elements and 10 aspheric surfaces. The focal length is 3.64 mm at f/2.05, with a half field of
40.1 degrees.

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
- Half field: 40.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.294 | air | stop |
| 2 | 1.544 | 0.461 | 1.544 / 55.9 | element 1, asphere |
| 3 | 3.415 | 0.313 | air | asphere |
| 4 | 2.981 | 0.224 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.024 | 0.176 | air | asphere |
| 6 | -65.613 | 0.599 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.666 | 0.269 | air | asphere |
| 8 | -0.865 | 0.303 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.286 | 0.16 | air | asphere |
| 10 | 1.82 | 0.9 | 1.535 / 55.7 | element 5, asphere |
| 11 | 1.522 | 0.6 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.535 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.3418 | 1.2494E-01 | -1.204E-02 | 2.7056E-02 | -2.9932E-02 | 6.0247E-02 | -3.5931E-02 | 0 |
| 3 | -1.1672 | -1.5032E-02 | -2.1427E-02 | 1.2076E-01 | -2.9821E-01 | 3.4496E-01 | -1.9599E-01 | 0 |
| 4 | -30 | -1.0873E-01 | -1.8322E-01 | -3.0982E-02 | 2.3477E-01 | -2.8397E-01 | 9.3828E-02 | 0 |
| 5 | 2.5262 | -2.2508E-01 | 9.4898E-02 | -3.3874E-01 | 5.4503E-01 | -4.636E-01 | 1.3796E-01 | 0 |
| 6 | -30 | -1.1456E-02 | 2.9401E-02 | 1.1647E-01 | -1.3406E-01 | 3.6453E-02 | -1.4613E-03 | 0 |
| 7 | -5.4891 | -1.1306E-01 | -1.529E-01 | 4.224E-01 | -2.2946E-01 | 3.5386E-02 | 6.9688E-04 | 0 |
| 8 | -3.2953 | 1.7798E-04 | -6.4342E-01 | 1.5316E+00 | -1.3456E+00 | 5.4878E-01 | -8.8337E-02 | 0 |
| 9 | -8.038 | -3.7202E-01 | 3.38E-01 | -1.488E-01 | 8.5288E-02 | -3.6088E-02 | 5.4638E-03 | 0 |
| 10 | -5.1279 | -3.741E-01 | 2.6905E-01 | -1.5055E-01 | 5.3157E-02 | -9.0968E-03 | 4.8809E-04 | 1.7064E-05 |
| 11 | -0.6339 | -2.3701E-01 | 1.0431E-01 | -3.9981E-02 | 1.0222E-02 | -1.6872E-03 | 1.6068E-04 | -6.8821E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.64 | mm | 0.0146 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.76 | mm | 0.0381 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.85 | mm | 0.0868 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.13 | mm | 0.025 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.74 | mm | 0.0459 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 329.88 | mm | 2.64 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
