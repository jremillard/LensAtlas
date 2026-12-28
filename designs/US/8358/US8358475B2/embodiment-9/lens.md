# Miniature camera lens, 4 elements, 3.27 mm, f/2.65

- lens: US8358475B2/embodiment-9
- source: US8358475B2
- example: Embodiment 9, TABLE-US-00025 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.27
- f_number: 2.65
- half_field_deg: 39.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 3.27 mm at f/2.65, with a
half field of 39.9 degrees.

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
- Half field: 39.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.68403 | 0.54 | 1.517 / 64.2 | element 1, asphere |
| 2 | 2.69418 | 0.05 | air | asphere |
| 3 | infinity | 0.019 | air | stop |
| 4 | 2.12584 | 0.328 | 1.544 / 55.9 | element 2, asphere |
| 5 | -88.1834 | 0.855 | air | asphere |
| 6 | -1.17512 | 0.502 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.27335 | 0.07 | air | asphere |
| 8 | 1.36251 | 0.738 | 1.544 / 55.9 | element 4, asphere |
| 9 | 1.1531 | 0.8 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.392 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.63572 | -4.54978E-02 | 7.29848E-04 | 6.97854E-02 | -2.6533E-01 | 2.95154E-01 | -5.40629E-02 | -9.33266E-02 |
| 2 | 9.74878 | -4.49878E-01 | 4.44918E-02 | 6.25509E-02 | -5.98549E-01 | 3.56135E-01 | -3.42016E-01 | 1.96849E-01 |
| 4 | 6.22917 | -4.53377E-01 | -1.26575E-01 | -3.51265E-02 | -9.96662E-01 | 6.1972E-01 | -5.16978E-01 | 5.99524E-01 |
| 5 | 143.55 | -5.02167E-02 | -4.22006E-01 | 6.37723E-01 | -9.22868E-01 | 3.62632E-01 | 2.88549E-01 | -2.09722E-01 |
| 6 | -10.9666 | -4.66462E-01 | 5.36627E-01 | -5.682E-01 | 3.99163E-01 | -8.48816E-02 | 1.17812E-02 | -3.45245E-02 |
| 7 | -0.561783 | -1.53705E-01 | 2.13619E-01 | -1.55871E-01 | 1.19689E-01 | 9.26172E-03 | -4.15562E-02 | 1.05233E-02 |
| 8 | -9.80072 | -9.34764E-02 | 3.59581E-02 | -6.14196E-03 | 4.50773E-04 | -6.54021E-05 | -1.61903E-05 | 2.85119E-06 |
| 9 | -4.07839 | -7.9744E-02 | 2.5287E-02 | -6.5277E-03 | 9.36668E-04 | -2.56824E-05 | -1.22174E-05 | 9.24761E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.27 | mm | 0.0131 | printed | TABLE-US-00025 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 72.08 | mm | 0.577 | printed | TABLE-US-00025 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.82 | mm | 0.0306 | printed | TABLE-US-00025 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 34.95 | mm | 0.28 | printed | TABLE-US-00025 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 57 | mm | 0.456 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
