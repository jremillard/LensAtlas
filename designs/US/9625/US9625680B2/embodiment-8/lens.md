# Miniature camera lens, 5 elements, 2.37 mm, f/2.45

- lens: US9625680B2/embodiment-8
- source: US9625680B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.37
- f_number: 2.45
- half_field_deg: 43.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing lens
assembly, image capturing apparatus and electronic device". It has 5 elements and 10 aspheric
surfaces. The focal length is 2.37 mm at f/2.45, with a half field of 43.4 degrees.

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
- Half field: 43.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.004 | air | stop |
| 2 | 3.36 | 0.387 | 1.544 / 55.9 | element 1, asphere |
| 3 | -3.869 | 0.198 | air | asphere |
| 4 | -3.748 | 0.5 | 1.544 / 55.9 | element 2, asphere |
| 5 | -0.922 | 0.106 | air | asphere |
| 6 | -0.505 | 0.499 | 1.514 / 56.8 | element 3, asphere |
| 7 | -0.953 | 0.05 | air | asphere |
| 8 | -1.223 | 0.28 | 1.64 / 23.3 | element 4, asphere |
| 9 | -2.737 | 0.03 | air | asphere |
| 10 | 0.715 | 0.587 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.031 | 0.7 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.415 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1 | -2.5796E-02 | -2.6031E+00 | 3.7523E+01 | -3.3469E+02 | 1.6361E+03 | -4.1165E+03 | 4.1099E+03 |
| 3 | -1 | -3.5069E-01 | 1.3861E+00 | -1.7908E+01 | 9.3098E+01 | -2.9435E+02 | 5.2508E+02 | -4.158E+02 |
| 4 | 1 | -1.8004E-01 | -2.1047E+00 | 1.0948E+01 | -5.4036E+01 | 9.7716E+01 | -6.1277E+01 | 0 |
| 5 | -6.6043 | 1.3607E-01 | -3.9093E+00 | 1.9805E+01 | -5.9671E+01 | 1.0148E+02 | -9.2234E+01 | 3.503E+01 |
| 6 | -3.8317 | -2.7188E-01 | -1.5655E-01 | 1.7854E+00 | 1.0566E+00 | -7.6115E+00 | 7.7394E+00 | -2.4935E+00 |
| 7 | -1.0001 | -3.0095E+00 | 1.3922E+01 | -3.6764E+01 | 5.808E+01 | -5.2281E+01 | 2.4561E+01 | -4.6391E+00 |
| 8 | -1 | -3.2139E+00 | 1.1955E+01 | -2.4239E+01 | 2.8723E+01 | -1.9419E+01 | 7.011E+00 | -1.0534E+00 |
| 9 | -2.731 | -1.1677E+00 | 2.8317E+00 | -3.8166E+00 | 3.0748E+00 | -1.4138E+00 | 3.451E-01 | -3.4095E-02 |
| 10 | -5.6022 | 1.2484E-01 | -1.6591E-01 | 8.3754E-02 | -2.4757E-02 | 4.2822E-03 | -3.7944E-04 | 0 |
| 11 | -2.7967 | 1.6562E-03 | -4.761E-02 | 2.5039E-02 | -6.4793E-03 | 8.5694E-04 | -5.0125E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.37 | mm | 0.00948 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.37 | mm | 0.027 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.11 | mm | 0.0169 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.37 | mm | 0.027 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.72 | mm | 0.0298 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.59 | mm | 0.0207 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
