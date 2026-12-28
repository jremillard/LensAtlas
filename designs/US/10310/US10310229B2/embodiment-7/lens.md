# Miniature camera lens, 6 elements, 4.11 mm, f/2.02

- lens: US10310229B2/embodiment-7
- source: US10310229B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.11
- f_number: 2.02
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 4.11 mm at f/2.02, with a half field of 37 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.903 | 0.312 | 1.544 / 55.9 | element 1, asphere |
| 2 | 2.411 | 0.148 | air | asphere |
| 3 | 1.917 | 0.52 | 1.544 / 55.9 | element 2, asphere |
| 4 | -18.437 | -0.015 | air | asphere |
| 5 | infinity | 0.036 | air | stop |
| 6 | 4.588 | 0.231 | 1.671 / 19.3 | element 3, asphere |
| 7 | 2.001 | 0.446 | air | asphere |
| 8 | 154.168 | 0.33 | 1.671 / 19.3 | element 4, asphere |
| 9 | infinity | 0.405 | air | asphere |
| 10 | -95.716 | 0.335 | 1.671 / 19.3 | element 5, asphere |
| 11 | infinity | 0.321 | air | asphere |
| 12 | 2.06 | 0.698 | 1.534 / 55.9 | element 6, asphere |
| 13 | 1.44 | 0.32 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.499 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.70004 | -3.8631E-02 | -1.2883E-02 | -3.771E-02 | 4.2935E-02 | -1.5479E-02 | 2.0156E-03 | 0 |
| 2 | -1.8431 | -7.861E-02 | -5.8774E-02 | 6.5587E-02 | 1.1654E-02 | -2.8652E-02 | 8.9222E-03 | 0 |
| 3 | -1.2802 | -2.3103E-02 | 2.877E-04 | -1.0018E-01 | 2.9486E-01 | -2.6262E-01 | 8.086E-02 | 0 |
| 4 | -89.099 | 3.9961E-02 | -1.7251E-01 | 3.326E-01 | -3.5895E-01 | 1.8972E-01 | -3.4371E-02 | 0 |
| 6 | 3.7476 | -1.4098E-02 | -3.3267E-02 | 2.5473E-01 | -3.9743E-01 | 2.6193E-01 | -5.5213E-02 | 0 |
| 7 | -12.32 | 1.3733E-01 | -9.5194E-02 | 1.8029E-01 | -1.3519E-01 | -1.36E-02 | 6.7069E-02 | 0 |
| 8 | -77.796 | -7.7644E-02 | -3.4202E-02 | 1.8806E-01 | -4.066E-01 | 4.6594E-01 | -2.4331E-01 | 3.654E-02 |
| 9 | 20 | -6.4303E-02 | -7.3951E-02 | 1.7959E-01 | -2.3897E-01 | 1.7117E-01 | -4.6347E-02 | 0 |
| 10 | -49.995 | -5.1773E-02 | -6.0762E-02 | 2.822E-01 | -7.6848E-01 | 8.8495E-01 | -5.0136E-01 | 1.0963E-01 |
| 11 | -1 | -2.1834E-01 | 4.1725E-01 | -5.6025E-01 | 4.292E-01 | -1.9685E-01 | 4.8688E-02 | -4.8599E-03 |
| 12 | -19.536 | -2.003E-01 | 1.0683E-01 | -3.2315E-02 | 5.9631E-03 | -6.4445E-04 | 3.7094E-05 | -8.7591E-07 |
| 13 | -6.5577 | -8.8063E-02 | 3.4338E-02 | -1.0155E-02 | 1.8551E-03 | -1.9026E-04 | 8.1158E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.11 | mm | 0.0164 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 13.66 | mm | 0.109 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.22 | mm | 0.0258 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.49 | mm | 0.0439 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 229.8 | mm | 1.84 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -142.67 | mm | 1.14 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -14.72 | mm | 0.118 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
