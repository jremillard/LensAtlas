# Miniature camera lens, 6 elements, 3.69 mm, f/2.08

- lens: US8743483B2/embodiment-6
- source: US8743483B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.69
- f_number: 2.08
- half_field_deg: 37.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens assembly". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.69 mm at f/2.08, with a half field of
37.9 degrees.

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
- Half field: 37.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.172 | air | stop |
| 2 | 1.542 | 0.25 | 1.64 / 23.3 | element 1, asphere |
| 3 | 1.205 | 0.046 | air | asphere |
| 4 | 1.446 | 0.558 | 1.544 / 55.9 | element 2, asphere |
| 5 | -146.033 | 0.28 | air | asphere |
| 6 | infinity | 0.27 | air |  |
| 7 | -2.685 | 0.281 | 1.64 / 23.3 | element 3, asphere |
| 8 | -6.293 | 0.223 | air | asphere |
| 9 | 2.473 | 0.284 | 1.64 / 23.3 | element 4, asphere |
| 10 | 2.733 | 0.348 | air | asphere |
| 11 | 4.147 | 0.418 | 1.544 / 55.9 | element 5, asphere |
| 12 | -2.379 | 0.05 | air | asphere |
| 13 | 1.69 | 0.32 | 1.544 / 55.9 | element 6, asphere |
| 14 | 0.714 | 0.4 | air | asphere |
| 15 | infinity | 0.11 | 1.517 / 64.2 |  |
| 16 | infinity | 0.668 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.8242 | -3.7754E-02 | -3.4497E-03 | -3.2383E-02 | -4.5201E-02 | 6.928E-02 | -2.9405E-02 |
| 3 | -1 | -1.0193E-01 | -3.1541E-02 | 2.5584E-02 | -1.7303E-01 | 1.5849E-01 | -3.7791E-02 |
| 4 | -1.3142 | -1.3633E-02 | 4.1536E-02 | -8.1091E-02 | 9.315E-02 | -1.5301E-02 | 0 |
| 5 | -100 | -4.4358E-02 | 2.119E-02 | -7.3875E-02 | 2.3864E-01 | -1.1594E-01 | 0 |
| 7 | 3.197 | -1.3933E-01 | -1.3911E-02 | -9.0847E-02 | 6.8453E-01 | -5.8018E-01 | 1.0979E-01 |
| 8 | 11.216 | -1.1506E-01 | -1.5916E-01 | 2.8E-01 | -5.1944E-02 | 1.1049E-02 | -1.8958E-02 |
| 9 | 1.56 | -1.6503E-02 | -1.83E-01 | 1.3902E-01 | -6.2202E-02 | 1.6976E-02 | -2.6211E-03 |
| 10 | -18.071 | 5.4688E-02 | -1.3463E-01 | 7.1237E-02 | -1.7642E-02 | 1.6708E-03 | 2.3021E-05 |
| 11 | -22.576 | 1.5201E-01 | -2.3241E-01 | 1.0533E-01 | -2.3561E-02 | 2.2311E-03 | 0 |
| 12 | 0.03069 | 5.1852E-01 | -5.7555E-01 | 3.083E-01 | -8.4898E-02 | 1.1478E-02 | -5.9989E-04 |
| 13 | -22.077 | -1.6367E-01 | -3.5221E-02 | 8.4401E-02 | -3.4078E-02 | 5.6601E-03 | -3.4669E-04 |
| 14 | -4.8606 | -2.0309E-01 | 1.1159E-01 | -3.6108E-02 | 6.313E-03 | -5.4519E-04 | 1.6949E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.69 | mm | 0.0148 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -12.13 | mm | 0.097 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.63 | mm | 0.021 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.55 | mm | 0.0604 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 28.49 | mm | 0.228 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.84 | mm | 0.0227 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.57 | mm | 0.0206 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
