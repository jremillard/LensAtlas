# Miniature camera lens, 5 elements, 3.6 mm, f/2.27

- lens: US8456758B1/embodiment-12
- source: US8456758B1
- example: Embodiment 12, TABLE-US-00044 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.6
- f_number: 2.27
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.6 mm at f/2.27, with a half field
of 37.5 degrees.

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
| 1 | infinity | -0.216 | air | stop |
| 2 | 1.38164 | 0.622 | 1.544 / 55.9 | element 1, asphere |
| 3 | 48.321 | 0.05 | air | asphere |
| 4 | -29.6259 | 0.256 | 1.64 / 23.3 | element 2, asphere |
| 5 | 4.3586 | 0.287 | air | asphere |
| 6 | 15.1492 | 0.46 | 1.544 / 55.9 | element 3, asphere |
| 7 | 25.068379 | 0.372 | air | asphere |
| 8 | -6.413913 | 0.423 | 1.64 / 23.3 | element 4, asphere |
| 9 | -74.174358 | 0.067 | air | asphere |
| 10 | 1.13097 | 0.554 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.01517 | 0.4 | air | asphere |
| 12 | infinity | 0.25 | 1.517 / 64.2 |  |
| 13 | infinity | 0.461 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.0457191 | -2.7327E-02 | 6.1314E-02 | -2.27988E-01 | 1.8351E-01 | -5.72448E-02 | -1.19416E-01 | 0 |
| 3 | 14.3813 | -1.71801E-01 | 3.66961E-01 | -7.80921E-01 | 9.71179E-02 | 9.51082E-01 | -6.50402E-01 | 0 |
| 4 | -90 | -9.81409E-02 | 4.91272E-01 | -6.85393E-01 | -3.97424E-01 | 1.79177E+00 | -1.0168E+00 | 0 |
| 5 | -90 | 1.51742E-01 | 1.36636E-01 | -4.23011E-01 | 1.18673E+00 | -1.6401E+00 | 1.02522E+00 | 0 |
| 6 | -90 | -1.05247E-01 | -2.68237E-01 | 9.43777E-01 | -1.14921E+00 | -2.95778E-01 | 1.91278E+00 | -1.26653E+00 |
| 7 | -1 | 5.21903E-03 | -4.72844E-01 | 9.15058E-01 | -1.00865E+00 | 6.25198E-01 | -1.52262E-01 | 0 |
| 8 | -90 | 4.78064E-01 | -1.29575E+00 | 2.16446E+00 | -2.83695E+00 | 2.44299E+00 | -1.22102E+00 | 2.59071E-01 |
| 9 | -90 | 3.09993E-02 | 7.1543E-02 | -2.98438E-01 | 3.10013E-01 | -1.66026E-01 | 4.53898E-02 | -4.91693E-03 |
| 10 | -7.20482 | -3.47473E-01 | 1.25152E-01 | -1.71724E-03 | -9.45138E-03 | 2.74136E-03 | -3.42708E-04 | 1.69097E-05 |
| 11 | -4.4376 | -2.29779E-01 | 1.2852E-01 | -5.67958E-02 | 1.64591E-02 | -2.64114E-03 | 1.73636E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.6 | mm | 0.051 | printed | TABLE-US-00044 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.6 | mm | 0.051 | printed | TABLE-US-00044 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.92 | mm | 0.0474 | printed | TABLE-US-00044 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 69.23 | mm | 0.554 | printed | TABLE-US-00044 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -11 | mm | 0.088 | printed | TABLE-US-00044 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 26.57 | mm | 0.213 | printed | TABLE-US-00044 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
