# Miniature camera lens, 5 elements, 2.9 mm, f/2.5

- lens: US8917458B2/embodiment-6
- source: US8917458B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.9
- f_number: 2.5
- half_field_deg: 37.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 2.9 mm at f/2.5, with a
half field of 37.6 degrees.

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
- Half field: 37.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.029 | air | stop |
| 2 | 1.91807 | 0.477 | 1.544 / 55.9 | element 1, asphere |
| 3 | -37.5879 | 0.225 | air | asphere |
| 4 | -7.7671 | 0.275 | 1.634 / 23.8 | element 2, asphere |
| 5 | 2.85986 | 0.162 | air | asphere |
| 6 | 2.75586 | 0.458 | 1.544 / 55.9 | element 3, asphere |
| 7 | 4.5047 | 0.196 | air | asphere |
| 8 | 3.4511 | 0.618 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.19262 | 0.293 | air | asphere |
| 10 | 2.58794 | 0.295 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.71798 | 0.6 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.303 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -11.7664 | 1.91786E-01 | -2.80271E-01 | 3.11197E-01 | -3.41593E-01 | -9.42319E-02 | -1.65949E-02 |
| 3 | -1 | -1.07707E-01 | -1.73126E-01 | 1.35502E-01 | -3.29301E-01 | -5.79924E-03 | -6.6585E-02 |
| 4 | -1 | -3.48309E-01 | -3.70807E-02 | 3.99993E-02 | -6.3587E-01 | 8.66233E-01 | -2.28404E-01 |
| 5 | -28.137 | -1.41852E-01 | -9.71645E-02 | 2.38851E-01 | -4.75256E-01 | 3.62136E-01 | -6.86556E-02 |
| 6 | 2.57234 | -1.76287E-01 | -5.1928E-02 | 2.26809E-01 | -4.15536E-01 | 2.4641E-01 | -2.17404E-02 |
| 7 | -20 | -2.75707E-01 | -6.05009E-02 | 1.37693E-01 | -6.95284E-02 | 3.81672E-02 | -6.26562E-04 |
| 8 | 0.108959 | -5.37759E-02 | 2.12714E-02 | -2.15404E-01 | 3.11459E-01 | -1.67809E-01 | 3.15711E-02 |
| 9 | -6.89774 | 6.67288E-02 | 1.28171E-01 | -1.36065E-01 | 6.20436E-02 | -1.73632E-02 | 2.4815E-03 |
| 10 | -1 | -2.61708E-01 | 5.2108E-02 | 3.59E-02 | -1.57515E-02 | -3.74E-03 | 1.79581E-03 |
| 11 | -3.46622 | -1.63329E-01 | 7.3296E-02 | -2.13706E-02 | 2.99309E-03 | -3.01879E-04 | 3.22867E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.9 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.37 | mm | 0.027 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.26 | mm | 0.0261 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.94 | mm | 0.0955 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.71 | mm | 0.0137 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.93 | mm | 0.0154 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
