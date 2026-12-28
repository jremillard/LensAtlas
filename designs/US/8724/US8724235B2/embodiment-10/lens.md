# Miniature camera lens, 3 elements, 1.88 mm, f/2.35

- lens: US8724235B2/embodiment-10
- source: US8724235B2
- example: Embodiment 10, TABLE-US-00028 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.88
- f_number: 2.35
- half_field_deg: 36.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Photographing lens system". It
has 3 elements and 6 aspheric surfaces. The focal length is 1.88 mm at f/2.35, with a half field of
36.2 degrees.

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
- Half field: 36.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.01 | air | stop |
| 2 | 1.6437 | 0.451 | 1.542 / 62.9 | element 1, asphere |
| 3 | -1.58101 | 0.355 | air | asphere |
| 4 | -0.45653 | 0.282 | 1.607 / 26.6 | element 2, asphere |
| 5 | -0.59069 | 0.035 | air | asphere |
| 6 | 1.70497 | 0.626 | 1.535 / 56.3 | element 3, asphere |
| 7 | 1.30102 | 0.3 | air | asphere |
| 8 | infinity | 0.2 | 1.517 / 64.2 |  |
| 9 | infinity | 0.357 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -14.904 | 2.34776E-02 | -3.21835E+00 | 1.33769E+01 | -4.94593E+01 | 5.81069E+00 | -3.67585E+01 | -2.03845E+01 |
| 3 | -1.61973 | -8.21166E-01 | -2.2311E-01 | 5.36526E-02 | 8.02117E+00 | -2.35364E+01 | -6.33723E+01 | 5.20995E+01 |
| 4 | -2.55585 | -1.53046E+00 | 6.61879E+00 | 3.24838E+01 | -1.84441E+02 | 2.49432E+02 | 4.03618E+01 | -1.92913E+02 |
| 5 | -1.79092 | -8.55235E-02 | 3.21317E-01 | 1.19092E+01 | 2.1711E+01 | -1.74048E+02 | 2.30777E+02 | -6.56121E+01 |
| 6 | -2.85882 | -6.91849E-01 | 1.15966E+00 | -9.66582E-01 | 4.2911E-01 | -7.75311E-03 | -1.58559E-01 | 6.22641E-02 |
| 7 | -3.94005 | -4.48722E-01 | 4.58025E-01 | -2.95447E-01 | 6.72158E-02 | 1.79965E-02 | -7.31724E-04 | -6.03514E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.88 | mm | 0.00752 | printed | TABLE-US-00028 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.56 | mm | 0.0125 | printed | TABLE-US-00028 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -16.08 | mm | 0.129 | printed | TABLE-US-00028 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -22.32 | mm | 0.179 | printed | TABLE-US-00028 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
