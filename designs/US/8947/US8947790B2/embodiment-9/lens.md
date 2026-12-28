# Miniature camera lens, 5 elements, 3.34 mm, f/2.2

- lens: US8947790B2/embodiment-9
- source: US8947790B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.34
- f_number: 2.2
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens assembly". It
has 5 elements and 10 aspheric surfaces. The focal length is 3.34 mm at f/2.2, with a half field of
40 degrees.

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
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.175 | air | stop |
| 2 | 1.571 | 0.553 | 1.54 / 56.1 | element 1, asphere |
| 3 | 2.695 | 0.077 | air | asphere |
| 4 | 2.146 | 0.33 | 1.583 / 30.2 | element 2, asphere |
| 5 | 2.209 | 0.218 | air | asphere |
| 6 | 12.032 | 0.423 | 1.572 / 56 | element 3, asphere |
| 7 | -5.74 | 0.43 | air | asphere |
| 8 | -7.653 | 0.481 | 1.65 / 21.4 | element 4, asphere |
| 9 | 6.51 | 0.05 | air | asphere |
| 10 | 1.345 | 0.879 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.397 | 0.4 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.256 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.13353 | -1.1792E-02 | 6.3775E-02 | -1.9325E-01 | 3.2094E-01 | -3.1732E-01 | 1.4526E-01 | -6.9053E-07 |
| 3 | -24.434 | -7.3289E-02 | -1.693E-01 | 6.7357E-01 | -1.4503E+00 | 1.3101E+00 | -2.2165E-01 | 1.0587E-06 |
| 4 | -3.8789 | -2.5578E-01 | -7.5585E-02 | 5.533E-01 | -1.1673E+00 | 1.0342E+00 | -1.2413E-01 | -1.0539E-06 |
| 5 | -1.6887 | -8.6363E-02 | -1.4093E-01 | 2.4801E-01 | -7.6793E-02 | -2.5887E-01 | 2.7252E-01 | 4.4987E-06 |
| 6 | -30 | -1.6255E-02 | -1.8234E-01 | -2.3775E-01 | 2.0722E+00 | -5.0208E+00 | 5.2993E+00 | -1.9572E+00 |
| 7 | -29.895 | -2.7039E-02 | -9.9034E-02 | -5.7172E-01 | 1.9151E+00 | -2.6686E+00 | 1.749E+00 | -3.7724E-01 |
| 8 | -30 | 2.8221E-01 | -6.3393E-01 | 5.7905E-01 | -4.0497E-01 | 1.4576E-01 | -2.9333E-02 | 9.1698E-03 |
| 9 | -30 | 8.0963E-02 | -1.4789E-01 | 9.0568E-02 | -3.9053E-02 | 1.2076E-02 | -2.1652E-03 | 1.6066E-04 |
| 10 | -1.0244 | -3.5987E-01 | 2.0015E-01 | -7.1674E-02 | 1.6737E-02 | -2.4304E-03 | 1.9946E-04 | -7.1057E-06 |
| 11 | -1.8146 | -1.7868E-01 | 9.1916E-02 | -3.9046E-02 | 1.1299E-02 | -1.9553E-03 | 1.8011E-04 | -6.7595E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.34 | mm | 0.0134 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.95 | mm | 0.0476 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 43.92 | mm | 0.351 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.85 | mm | 0.0548 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.34 | mm | 0.0427 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 9.55 | mm | 0.0764 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
