# Miniature camera lens, 4 elements, 3.67 mm, f/1.38

- lens: US11662551B2/embodiment-1
- source: US11662551B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.67
- f_number: 1.38
- half_field_deg: 35.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens assembly, image
capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length
is 3.67 mm at f/1.38, with a half field of 35.6 degrees.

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
- Half field: 35.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.84 | 1 | 1.66 / 20.4 | element 1, asphere |
| 2 | 4.54 | 0.223 | air | asphere |
| 3 | infinity | 0.454 | air | stop |
| 4 | -5.246 | 0.25 | 1.66 / 20.4 | element 2, asphere |
| 5 | 39.786 | -0.139 | air | asphere |
| 6 | infinity | 0.271 | air |  |
| 7 | -99.846 | 0.73 | 1.66 / 20.4 | element 3, asphere |
| 8 | -3.192 | 0.562 | air | asphere |
| 9 | 1.777 | 0.56 | 1.614 / 26 | element 4, asphere |
| 10 | 1.272 | 0.5 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.2 |  |
| 12 | infinity | 0.348 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.7627E-02 | 7.4016E-02 | -1.4277E-01 | 1.5933E-01 | -9.9443E-02 | 3.2582E-02 | -4.3392E-03 |
| 2 | -87.683 | 1.1865E-01 | -1.8129E-01 | 2.9005E-01 | -3.5044E-01 | 2.7227E-01 | -1.1838E-01 | 2.124E-02 |
| 4 | 0 | -1.2983E-01 | 7.84E-03 | 4.5976E-01 | -1.8077E+00 | 3.1226E+00 | -2.8141E+00 | 1.2892E+00 |
| 5 | 0 | -2.2056E-01 | 5.1509E-01 | -1.2163E+00 | 1.7955E+00 | -1.8059E+00 | 1.2282E+00 | -4.9724E-01 |
| 7 | -85.116 | -1.4337E-01 | 2.4641E-01 | -7.2664E-01 | 1.8342E+00 | -3.5044E+00 | 4.181E+00 | -2.8989E+00 |
| 8 | -47.8 | -3.3799E-01 | 5.4575E-01 | -8.9671E-01 | 1.151E+00 | -1.0342E+00 | 6.0579E-01 | -2.1513E-01 |
| 9 | -1 | -3.5767E-01 | 1.8957E-01 | -9.3121E-02 | 4.1446E-02 | -1.2999E-02 | 2.6084E-03 | -3.1983E-04 |
| 10 | -1 | -3.1855E-01 | 1.8116E-01 | -8.7239E-02 | 3.0962E-02 | -7.8324E-03 | 1.3733E-03 | -1.5815E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 4 | -2.3586E-01 | 0 |
| 5 | 8.8513E-02 | 0 |
| 7 | 1.0775E+00 | -1.6738E-01 |
| 8 | 4.1731E-02 | -3.3905E-03 |
| 9 | 2.1936E-05 | -6.4778E-07 |
| 10 | 1.0713E-05 | -3.2155E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.67 | mm | 0.0147 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.09 | mm | 0.0327 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.01 | mm | 0.0561 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.98 | mm | 0.0398 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -12.62 | mm | 0.101 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  conic constants.
