# Miniature camera lens, 6 elements, 3.94 mm, f/2.2

- lens: US9448385B2/embodiment-10
- source: US9448385B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.94
- f_number: 2.2
- half_field_deg: 39.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens assembly".
It has 6 elements and 12 aspheric surfaces. The focal length is 3.94 mm at f/2.2, with a half field
of 39.3 degrees.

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
- Half field: 39.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.25 | air | stop |
| 2 | 1.566 | 0.603 | 1.544 / 55.9 | element 1, asphere |
| 3 | -23.142 | 0.05 | air | asphere |
| 4 | -4.628 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | 31.447 | 0.348 | air | asphere |
| 6 | 66.021 | 0.377 | 1.64 / 23.3 | element 3, asphere |
| 7 | 36.242 | 0.29 | air | asphere |
| 8 | -1.853 | 0.513 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.249 | 0.089 | air | asphere |
| 10 | 2.749 | 0.32 | 1.64 / 23.3 | element 5, asphere |
| 11 | 1.988 | 0.361 | air | asphere |
| 12 | 2.268 | 0.38 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.253 | 0.4 | air | asphere |
| 14 | infinity | 0.175 | 1.517 / 64.2 |  |
| 15 | infinity | 0.608 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.15259 | -1.9383E-02 | 7.1882E-02 | -2.618E-01 | 3.3773E-01 | -1.9383E-01 | 0 | 0 |
| 3 | -70 | -6.4641E-02 | -1.2497E-01 | 6.7565E-01 | -1.1061E+00 | 8.0537E-01 | -2.3117E-01 | 0 |
| 4 | -39.805 | -6.3114E-02 | -8.3987E-03 | 7.4955E-01 | -1.5074E+00 | 1.2895E+00 | -3.8168E-01 | 0 |
| 5 | -8.7683 | -1.0895E-02 | 6.227E-02 | 1.9392E-01 | -5.198E-01 | 3.4634E-01 | 1.6287E-02 | 0 |
| 6 | -50 | -2.6624E-01 | 4.7227E-01 | -2.5723E+00 | 6.8765E+00 | -1.0396E+01 | 8.2775E+00 | -2.6001E+00 |
| 7 | -43.576 | -1.451E-01 | 2.2437E-01 | -8.705E-01 | 1.6778E+00 | -1.8258E+00 | 1.0632E+00 | -2.3834E-01 |
| 8 | -6.0522 | 5.762E-03 | 8.5144E-02 | -1.0764E-01 | 4.6849E-02 | -5.7296E-03 | 0 | 0 |
| 9 | -1.4965 | 2.9591E-02 | -5.3307E-03 | 5.124E-03 | 5.5027E-02 | -5.5038E-02 | 1.8994E-02 | -2.3318E-03 |
| 10 | -9.7604 | -1.1843E-01 | 3.7823E-02 | -3.1114E-02 | 8.2675E-03 | -5.9937E-04 | 0 | 0 |
| 11 | -15.705 | -7.2056E-02 | -5.0018E-04 | 9.6109E-03 | -1.0052E-02 | 4.5596E-03 | -8.7238E-04 | 5.857E-05 |
| 12 | -40.875 | -2.8788E-01 | 1.6525E-01 | -5.7811E-02 | 1.5191E-02 | -2.7787E-03 | 2.9782E-04 | -1.3839E-05 |
| 13 | -9.6655 | -1.6534E-01 | 9.4567E-02 | -4.0919E-02 | 1.2563E-02 | -2.4633E-03 | 2.6702E-04 | -1.2022E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.94 | mm | 0.0158 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.72 | mm | 0.0218 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.29 | mm | 0.0503 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -126.21 | mm | 1.01 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.42 | mm | 0.0434 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -13.44 | mm | 0.108 | printed | TABLE-US-00027 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -6.02 | mm | 0.0482 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
