# Miniature camera lens, 5 elements, 3.71 mm, f/2.25

- lens: US8786962B2/embodiment-3
- source: US8786962B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.71
- f_number: 2.25
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing system". It has
5 elements and 10 aspheric surfaces. The focal length is 3.71 mm at f/2.25, with a half field of
37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.19 | air | stop |
| 2 | 1.63055 | 0.56 | 1.544 / 55.9 | element 1, asphere |
| 3 | 14.0331 | 0.249 | air | asphere |
| 4 | -3.4408 | 0.25 | 1.64 / 23.3 | element 2, asphere |
| 5 | 13.2131 | 0.193 | air | asphere |
| 6 | 3.5898 | 0.334 | 1.544 / 55.9 | element 3, asphere |
| 7 | -4.9823 | 0.467 | air | asphere |
| 8 | -0.82237 | 0.275 | 1.64 / 23.3 | element 4, asphere |
| 9 | -0.94633 | 0.172 | air | asphere |
| 10 | 2.23044 | 0.782 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.48594 | 0.7 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.419 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.117813 | -7.78884E-03 | -5.15337E-03 | -1.16683E-01 | 2.30406E-01 | -2.28241E-01 | -2.88318E-02 |
| 3 | -32.337 | -9.58802E-02 | 3.539E-02 | -2.18448E-01 | -6.38196E-02 | 2.93819E-01 | -1.69545E-01 |
| 4 | -50 | -4.0438E-01 | 7.05899E-01 | -1.27003E+00 | 1.26025E+00 | -4.62802E-01 | 4.03185E-02 |
| 5 | -1 | -3.4131E-01 | 6.38888E-01 | -8.88038E-01 | 6.27119E-01 | -5.94767E-02 | -1.08096E-01 |
| 6 | -50 | -2.01871E-01 | 1.04822E-01 | -1.53514E-01 | 1.01972E-01 | -1.92765E-01 | 7.08013E-02 |
| 7 | -1 | -2.00619E-01 | 1.80182E-01 | -2.55366E-01 | 3.45066E-01 | -2.76574E-01 | 1.03634E-01 |
| 8 | -1.88659 | -1.81232E-01 | 1.76064E-01 | -5.54239E-02 | 1.38352E-01 | -9.47342E-02 | 1.1051E-02 |
| 9 | -1.61075 | -1.04693E-01 | 1.19025E-01 | -3.57515E-02 | 1.9705E-02 | 3.73094E-03 | -4.83792E-03 |
| 10 | -11.2949 | -1.26365E-01 | 1.50564E-02 | 3.99908E-03 | -7.31321E-05 | -1.56813E-04 | 7.66529E-06 |
| 11 | -4.68888 | -1.0254E-01 | 3.78592E-02 | -1.2214E-02 | 2.71373E-03 | -3.56499E-04 | 2.03009E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.71 | mm | 0.0148 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.34 | mm | 0.0267 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.24 | mm | 0.0339 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.89 | mm | 0.0311 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -72.99 | mm | 0.584 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -12.99 | mm | 0.104 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
