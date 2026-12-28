# Miniature camera lens, 5 elements, 6 mm, f/2.6

- lens: US9864171B2/embodiment-3
- source: US9864171B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6
- f_number: 2.6
- half_field_deg: 19.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing lens
assembly, image capturing device and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 6 mm at f/2.6, with a half field of 19.9 degrees.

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
- Half field: 19.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.624 | 0.8 | 1.544 / 55.9 | element 1, asphere |
| 2 | 77.658 | 0.086 | air | asphere |
| 3 | infinity | 0.083 | air | stop |
| 4 | 14.237 | 0.2 | 1.65 / 21.4 | element 2, asphere |
| 5 | 4.143 | 0.235 | air | asphere |
| 6 | -173.067 | 0.8 | 1.639 / 23.5 | element 3, asphere |
| 7 | 6.723 | 1.146 | air | asphere |
| 8 | -85.231 | 0.468 | 1.544 / 55.9 | element 4, asphere |
| 9 | 2.912 | 0.081 | air | asphere |
| 10 | 8.008 | 0.695 | 1.639 / 23.5 | element 5, asphere |
| 11 | -62.589 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.653 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.2496 | 1.3674E-03 | 6.7335E-03 | -1.7916E-03 | -5.1486E-04 | 9.8719E-04 | 0 | 0 |
| 2 | 90 | -9.2159E-02 | 2.2742E-01 | -2.2772E-01 | 1.0353E-01 | -9.1616E-03 | -5.1249E-03 | 0 |
| 4 | -19.22 | -2.7626E-01 | 9.2892E-01 | -1.2663E+00 | 9.7071E-01 | -3.7271E-01 | 4.082E-02 | 0 |
| 5 | 0.1713 | -2.668E-01 | 9.5716E-01 | -1.3365E+00 | 1.1905E+00 | -4.6229E-01 | 0 | 0 |
| 6 | 51 | -9.2617E-02 | 8.0719E-02 | 2.5772E-01 | -6.1637E-01 | 6.0925E-01 | -2.3486E-01 | 0 |
| 7 | 39.268 | -3.1413E-02 | 2.0919E-02 | 5.0987E-02 | -1.1699E-01 | 1.1701E-01 | -5.2777E-02 | 0 |
| 8 | -90 | -1.4823E-01 | -6.3698E-02 | 5.3188E-02 | -1.0236E-02 | 1.3216E-04 | 2.7646E-04 | -9.8233E-04 |
| 9 | -0.77373 | -1.5192E-01 | 3.4122E-03 | 4.2224E-02 | -3.0335E-02 | 1.0053E-02 | -1.617E-03 | 7.813E-05 |
| 10 | -61.431 | -9.782E-02 | 9.4294E-02 | -4.8953E-02 | 1.2852E-02 | -2.1264E-03 | 2.0234E-04 | -1.6131E-05 |
| 11 | 69.783 | -9.2366E-02 | 6.2462E-02 | -2.2541E-02 | 3.6325E-03 | -2.7821E-04 | -1.5334E-06 | 1.3966E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.04 | mm | 0.0243 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.06 | mm | 0.0725 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -10.11 | mm | 0.0809 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.17 | mm | 0.0414 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 11.15 | mm | 0.0892 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
