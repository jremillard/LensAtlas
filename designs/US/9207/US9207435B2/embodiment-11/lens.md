# Miniature camera lens, 5 elements, 3.76 mm, f/2.4

- lens: US9207435B2/embodiment-11
- source: US9207435B2
- example: Embodiment 11, TABLE-US-00030 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.76
- f_number: 2.4
- half_field_deg: 37.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens system,
imaging device and mobile terminal". It has 5 elements and 10 aspheric surfaces. The focal length is
3.76 mm at f/2.4, with a half field of 37.2 degrees.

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
- Half field: 37.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.782 | 0.489 | 1.548 / 45.7 | element 1, asphere |
| 2 | -5.687 | -0.076 | air | asphere |
| 3 | infinity | 0.146 | air | stop |
| 4 | -2.254 | 0.265 | 1.65 / 21.4 | element 2, asphere |
| 5 | -17.24 | 0.145 | air | asphere |
| 6 | 1.479 | 0.272 | 1.65 / 21.4 | element 3, asphere |
| 7 | 1.526 | 0.588 | air | asphere |
| 8 | 7.93 | 0.425 | 1.544 / 55.9 | element 4, asphere |
| 9 | 13.292 | 0.522 | air | asphere |
| 10 | 1.86 | 0.687 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.384 | 0.5 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -2.9715 | -3.7698E-03 | -2.5351E-02 | -2.2333E-01 | 1.3933E-01 | -1.8116E-01 | 1.6236E-01 |
| 2 | -1 | -1.2176E-01 | -1.4762E-01 | 7.6119E-01 | -1.2957E+00 | 8.5911E-01 | -1.1867E-01 |
| 4 | -10.416 | 1.3986E-01 | -1.2238E-01 | 4.5795E-01 | -4.6177E-01 | 1.9351E-01 | 0 |
| 5 | 10 | 1.962E-01 | -9.4454E-02 | 1.8698E-01 | -3.5494E-01 | 2.1835E-01 | 0 |
| 6 | -1.4067 | -1.6209E-01 | 1.6884E-01 | -2.4027E-01 | 2.5213E-01 | -1.2596E-01 | 0 |
| 7 | -2.2337 | -5.4191E-02 | 3.3702E-02 | -1.1557E-02 | 1.0388E-02 | 2.0149E-02 | -1.7346E-02 |
| 8 | -1 | -5.4528E-02 | 3.598E-02 | -5.9411E-02 | 6.5311E-02 | -4.7776E-02 | 1.2861E-02 |
| 9 | 10 | -1.4685E-01 | 1.0683E-01 | -4.0944E-02 | 6.9281E-03 | 1.0756E-05 | -2.5244E-04 |
| 10 | -0.74867 | -2.5197E-01 | 1.8688E-02 | 2.0396E-02 | -4.0643E-03 | -2.2322E-04 | 6.7106E-05 |
| 11 | -1.191 | -1.9585E-01 | 6.5425E-02 | -1.8482E-02 | 3.4962E-03 | -3.7876E-04 | 1.7237E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.76 | mm | 0.015 | printed | TABLE-US-00030 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.53 | mm | 0.0202 | printed | TABLE-US-00030 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.02 | mm | 0.0322 | printed | TABLE-US-00030 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 22.44 | mm | 0.18 | printed | TABLE-US-00030 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 35.14 | mm | 0.281 | printed | TABLE-US-00030 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -20.21 | mm | 0.162 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
