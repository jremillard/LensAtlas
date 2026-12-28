# Miniature camera lens, 5 elements, 2.12 mm, f/2.2

- lens: US8780460B2/embodiment-4
- source: US8780460B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.12
- f_number: 2.2
- half_field_deg: 36.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens system". It has
5 elements and 10 aspheric surfaces. The focal length is 2.12 mm at f/2.2, with a half field of 36.2
degrees.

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
| 1 | infinity | -0.106 | air | stop |
| 2 | 1.108 | 0.314 | 1.544 / 55.9 | element 1, asphere |
| 3 | 1.547 | 0.08 | air | asphere |
| 4 | 0.917 | 0.244 | 1.544 / 55.9 | element 2, asphere |
| 5 | 1.018 | 0.178 | air | asphere |
| 6 | -11.586 | 0.524 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.584 | 0.05 | air | asphere |
| 8 | -0.478 | 0.262 | 1.65 / 21.4 | element 4, asphere |
| 9 | -0.737 | 0.05 | air | asphere |
| 10 | 1.297 | 0.373 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.626 | 0.4 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.259 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.032279 | -5.6548E-02 | 5.6567E-01 | -2.5754E+00 | 7.2142E+00 | -1.2894E+01 | -1.4193E+00 | 0 |
| 3 | -20.192 | -5.5303E-01 | 9.4222E-01 | -3.7227E+00 | 1.3948E+00 | -8.1168E+00 | -1.0239E+01 | 0 |
| 4 | -1.0959 | -1.4501E+00 | -2.5585E-02 | -2.6121E+00 | -1.502E+00 | -1.2137E+01 | -1.7379E+01 | 0 |
| 5 | -0.99339 | -2.9478E-01 | -1.8357E+00 | 1.5877E+00 | 1.4332E+01 | -4.9117E+01 | 3.137E+01 | 0 |
| 6 | -30 | -3.847E-02 | -7.5644E-01 | 5.0118E+00 | -5.8992E+00 | -1.1412E+01 | 3.826E+01 | -5.5416E+01 |
| 7 | -2.3596 | 7.478E-02 | -9.2601E-01 | 2.6869E+00 | -5.5622E+00 | 5.7106E+00 | 7.2285E-01 | 0 |
| 8 | -3.1826 | 5.1557E-01 | -9.7006E-01 | 4.2016E+00 | -1.7964E+01 | 3.7156E+01 | -4.0348E+01 | 1.5225E+01 |
| 9 | -5.5694 | -1.3518E-01 | 1.9014E+00 | -5.2751E+00 | 8.8262E+00 | -8.3489E+00 | 3.7305E+00 | -5.2384E-01 |
| 10 | -1.8419 | -1.5935E+00 | 3.9097E+00 | -7.8812E+00 | 1.0981E+01 | -8.9555E+00 | 3.8469E+00 | -6.7666E-01 |
| 11 | -4.8705 | -6.1311E-01 | 1.2043E+00 | -1.9542E+00 | 2.0558E+00 | -1.33E+00 | 4.7708E-01 | -7.1738E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.12 | mm | 0.00848 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.74 | mm | 0.0459 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 9.18 | mm | 0.0734 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.11 | mm | 0.00888 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.48 | mm | 0.0278 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.76 | mm | 0.0221 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
