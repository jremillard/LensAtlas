# Miniature camera lens, 4 elements, 3.23 mm, f/2.5

- lens: US9904034B2/embodiment-10
- source: US9904034B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.23
- f_number: 2.5
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens system,
image capturing apparatus and electronic device". It has 4 elements and 8 aspheric surfaces. The
focal length is 3.23 mm at f/2.5, with a half field of 42 degrees.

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
- Half field: 42.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop |
| 2 | 1.648 | 0.617 | 1.544 / 56 | element 1, asphere |
| 3 | 8.534 | 0.415 | air | asphere |
| 4 | -2.361 | 0.276 | 1.65 / 21.4 | element 2, asphere |
| 5 | -4.086 | 0.336 | air | asphere |
| 6 | -7.337 | 0.803 | 1.535 / 55.8 | element 3, asphere |
| 7 | -1.018 | 0.271 | air | asphere |
| 8 | 1.778 | 0.308 | 1.535 / 55.8 | element 4, asphere |
| 9 | 0.667 | 0.66 | air | asphere |
| 10 | infinity | 0.28 | 1.517 / 64.2 |  |
| 11 | infinity | 0.352 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.91514 | 1.5842E-02 | -2.2587E-02 | 1.2326E-02 | -7.9095E-02 | 0 | 0 | 0 |
| 3 | -90 | -6.5878E-02 | -6.3303E-02 | -1.5059E-01 | 3.6709E-02 | 0 | 0 | 0 |
| 4 | 5.101 | -1.826E-01 | 2.6984E-02 | -7.9126E-02 | 3.3107E-01 | -1.6172E-02 | 0 | 0 |
| 5 | 5.6321 | -8.8105E-02 | -4.8775E-02 | 3.0659E-01 | -3.7363E-01 | 4.1609E-01 | -1.699E-01 | 0 |
| 6 | 3.0197 | 9.9602E-02 | -1.1785E-01 | 9.5574E-02 | -4.2194E-02 | 9.058E-03 | -7.4667E-04 | 0 |
| 7 | -1.7857 | 2.2922E-01 | -2.2681E-01 | 1.2845E-01 | -3.1928E-02 | 1.2191E-03 | 7.3224E-04 | -8.7491E-05 |
| 8 | -40.503 | -4.7387E-03 | -8.339E-02 | 4.8518E-02 | -1.2006E-02 | 1.5489E-03 | -1.0197E-04 | 2.6811E-06 |
| 9 | -4.4212 | -4.9825E-02 | 1.9969E-03 | 3.8947E-03 | -1.5714E-03 | 2.7269E-04 | -2.1763E-05 | 6.4339E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.23 | mm | 0.0129 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.64 | mm | 0.0291 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.18 | mm | 0.0734 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.12 | mm | 0.017 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.21 | mm | 0.0177 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
