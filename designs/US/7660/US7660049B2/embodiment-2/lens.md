# Miniature camera lens, 4 elements, 3.88 mm, f/2.8

- lens: US7660049B2/embodiment-2
- source: US7660049B2
- example: Embodiment 2, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.88
- f_number: 2.8
- half_field_deg: 29.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical lens system for
taking image". It has 4 elements and 8 aspheric surfaces. The focal length is 3.88 mm at f/2.8, with
a half field of 29.7 degrees.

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
- Half field: 29.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.023 | air | stop |
| 2 | 2.77018 | 0.45 | 1.543 / 60.3 | element 1, asphere |
| 3 | 1.47571 | 0.315 | air | asphere |
| 4 | 1.63115 | 1.6 | 1.543 / 60.3 | element 2, asphere |
| 5 | -1.17569 | 0.311 | air | asphere |
| 6 | -0.60742 | 0.844 | 1.583 / 30.2 | element 3, asphere |
| 7 | -2.30829 | 0.07 | air | asphere |
| 8 | 2.06716 | 1.6 | 1.53 / 55.8 | element 4, asphere |
| 9 | 9.7891 | 0.2 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.1 |  |
| 11 | infinity | 0.2 | air |  |
| 12 | infinity | 0.46 | 1.517 / 64.1 |  |
| 13 | infinity | 0.544 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -23.7038 | 1.47536E-02 | -6.6091E-02 | 1.34208E-01 | -1.23247E-01 | 0 |
| 3 | -7.47166 | -1.84773E-03 | -4.46794E-02 | 8.63422E-02 | -5.4914E-02 | 0 |
| 4 | -3.73352 | -2.92589E-02 | 3.66751E-02 | -4.30011E-02 | 2.309245E-02 | -4.24698E-03 |
| 5 | -0.794688 | 4.70838E-02 | 9.23417E-03 | -1.45041E-02 | 4.71118E-03 | 0 |
| 6 | -1.64956 | 1.23117E-01 | -5.30891E-02 | -1.07191E-04 | 1.17912E-02 | 0 |
| 7 | -4.6896 | 7.56804E-02 | -2.31918E-02 | 6.67447E-03 | -1.33137E-03 | 0 |
| 8 | -6.7911 | 1.68079E-04 | -6.8625E-03 | 1.76015E-03 | -3.60373E-04 | 0 |
| 9 | 19.3021 | 8.4949E-03 | -6.94995E-03 | 6.35681E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.88 | mm | 0.0155 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.62 | mm | 0.053 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.57 | mm | 0.0126 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -1.73 | mm | 0.0138 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.61 | mm | 0.0369 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
