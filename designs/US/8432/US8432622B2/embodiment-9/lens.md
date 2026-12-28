# Wide-angle lens, 4 elements, 1.78 mm, f/2.2

- lens: US8432622B2/embodiment-9
- source: US8432622B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.78
- f_number: 2.2
- half_field_deg: 50.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system". It
has 4 elements and 8 aspheric surfaces. The focal length is 1.78 mm at f/2.2, with a half field of
50.7 degrees.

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
- Half field: 50.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.9603 | 0.717 | 1.535 / 56.3 | element 1, asphere |
| 2 | 2.49569 | 2.07 | air | asphere |
| 3 | infinity | 0.145 | air | stop |
| 4 | -9.8785 | 1.555 | 1.535 / 56.3 | element 2, asphere |
| 5 | -0.66927 | 0.316 | air | asphere |
| 6 | -1.02967 | 0.4 | 1.607 / 26.6 | element 3, asphere |
| 7 | 1.07399 | 0.118 | air | asphere |
| 8 | 1.29018 | 1.777 | 1.535 / 56.3 | element 4, asphere |
| 9 | -1.33379 | 1 | air | asphere |
| 10 | infinity | 0.5 | 1.517 / 64.2 |  |
| 11 | infinity | 0.602 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 3 | 9.76518E-03 | -4.30502E-04 | 2.52885E-06 | 3.01439E-07 |
| 2 | -0.00531971 | 1.25356E-02 | 1.25394E-03 | 2.24508E-04 | -2.68964E-04 |
| 4 | -14.241 | -1.35093E-01 | 3.80655E-02 | -7.0767E-01 | 7.28094E-01 |
| 5 | -2.31528 | -1.09211E-01 | -9.74569E-03 | 9.38469E-04 | -1.58212E-02 |
| 6 | -5.50718 | -4.49345E-02 | 6.15831E-03 | 3.66338E-03 | 2.55534E-04 |
| 7 | -15.2287 | -1.48106E-02 | 4.87647E-03 | -1.12594E-03 | -8.44516E-05 |
| 8 | -20 | 1.25664E-02 | -1.63343E-03 | 3.86538E-04 | 2.26974E-07 |
| 9 | -1.05412 | 2.45512E-02 | -4.18749E-03 | 1.93976E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.78 | mm | 0.00712 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.06 | mm | 0.0485 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.27 | mm | 0.0102 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -0.81 | mm | 0.00648 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.61 | mm | 0.0129 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
