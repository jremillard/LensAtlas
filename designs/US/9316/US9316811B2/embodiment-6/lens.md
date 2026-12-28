# Miniature camera lens, 6 elements, 5.55 mm, f/2.28

- lens: US9316811B2/embodiment-6
- source: US9316811B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.55
- f_number: 2.28
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens assembly,
image capturing device and mobile terminal". It has 6 elements and 12 aspheric surfaces. The focal
length is 5.55 mm at f/2.28, with a half field of 35 degrees.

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
- Half field: 35.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.002 | 0.837 | 1.544 / 55.9 | element 1, asphere |
| 2 | -47.592 | -0.041 | air | asphere |
| 3 | infinity | 0.139 | air | stop |
| 4 | -5.196 | 0.25 | 1.634 / 23.8 | element 2, asphere |
| 5 | -100 | 0.288 | air | asphere |
| 6 | 5.85 | 0.365 | 1.544 / 55.9 | element 3, asphere |
| 7 | 13.262 | 0.436 | air | asphere |
| 8 | -4.279 | 0.752 | 1.634 / 23.8 | element 4, asphere |
| 9 | -4.459 | 0.222 | air | asphere |
| 10 | -101.272 | 0.869 | 1.583 / 30.2 | element 5, asphere |
| 11 | 4.594 | 0.277 | air | asphere |
| 12 | 3.465 | 1.009 | 1.535 / 55.7 | element 6, asphere |
| 13 | 2.644 | 0.3 | air | asphere |
| 14 | infinity | 0.175 | 1.517 / 64.2 |  |
| 15 | infinity | 0.544 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.0001 | 8.6777E-03 | 6.9754E-03 | -7.2223E-03 | -7.3052E-03 | 1.4893E-02 | -1.0043E-02 | 2.0877E-03 |
| 2 | -90 | -2.2733E-02 | 9.4701E-03 | -4.1389E-02 | 9.0885E-02 | -1.002E-01 | 5.2493E-02 | -1.0545E-02 |
| 4 | -90 | -6.1707E-02 | 1.3636E-01 | -2.1748E-01 | 2.9856E-01 | -2.641E-01 | 1.2851E-01 | -2.5336E-02 |
| 5 | -90 | 1.7679E-02 | -8.7136E-03 | 3.7975E-02 | -3.3205E-02 | 7.9529E-03 | 4.5922E-03 | -1.1971E-03 |
| 6 | -36.912 | -2.9398E-02 | 5.2942E-03 | -9.6158E-02 | 1.9316E-01 | -1.8091E-01 | 8.409E-02 | -1.4374E-02 |
| 7 | 0.38823 | -1.5742E-02 | -4.472E-02 | 3.3241E-02 | -4.4519E-02 | 5.4013E-02 | -3.5063E-02 | 8.76E-03 |
| 8 | 0.25581 | 1.8109E-02 | -7.995E-02 | 6.4696E-02 | -3.5318E-02 | -2.1465E-02 | 3.3589E-02 | -1.201E-02 |
| 9 | -6.4759 | 4.7322E-02 | -8.8378E-02 | 6.8608E-02 | -4.4493E-02 | 1.9282E-02 | -4.5181E-03 | 4.6651E-04 |
| 10 | -32.76 | 2.281E-02 | -5.9943E-02 | 3.218E-02 | -1.4906E-02 | 2.8033E-03 | 1.4445E-04 | -5.719E-05 |
| 11 | -37.7 | -3.5218E-02 | 2.5381E-02 | -1.3627E-02 | 3.9581E-03 | -6.4722E-04 | 5.7048E-05 | -2.1255E-06 |
| 12 | -1.3691 | -1.3266E-01 | 5.1058E-02 | -1.2479E-02 | 2.0818E-03 | -2.2703E-04 | 1.4398E-05 | -3.9957E-07 |
| 13 | -1.1739 | -7.7262E-02 | 2.1143E-02 | -4.8257E-03 | 7.4383E-04 | -6.9351E-05 | 3.5063E-06 | -7.4039E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.55 | mm | 0.0222 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.55 | mm | 0.0284 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.65 | mm | 0.0692 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 18.91 | mm | 0.151 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 268.04 | mm | 2.14 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.51 | mm | 0.0601 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -36.46 | mm | 0.292 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
