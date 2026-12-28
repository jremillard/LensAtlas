# Miniature camera lens, 5 elements, 4.2 mm, f/2.85

- lens: US8451545B2/embodiment-7
- source: US8451545B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.2
- f_number: 2.85
- half_field_deg: 34.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical
system". It has 5 elements and 10 aspheric surfaces. The focal length is 4.2 mm at f/2.85, with a
half field of 34.5 degrees.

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
- Half field: 34.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.70067 | 0.516 | 1.544 / 55.9 | element 1, asphere |
| 2 | 10.6808 | 0.05 | air | asphere |
| 3 | infinity | 0.064 | air | stop |
| 4 | 2.9799 | 0.25 | 1.634 / 23.8 | element 2, asphere |
| 5 | 1.70863 | 0.513 | air | asphere |
| 6 | -39.2134 | 0.401 | 1.544 / 55.9 | element 3, asphere |
| 7 | -7.6905 | 0.558 | air | asphere |
| 8 | -9.9643 | 0.833 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.84992 | 0.228 | air | asphere |
| 10 | -1.44245 | 0.28 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.69859 | 0.5 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.558 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.838613 | -1.43412E-02 | -1.403E-03 | 3.72223E-02 | -8.58912E-02 | 7.3063E-02 | -6.77788E-03 |
| 2 | -30.5112 | -5.60888E-02 | 1.11809E-01 | 7.9369E-02 | -1.95881E-01 | -4.32284E-01 | 8.63941E-01 |
| 4 | -0.0480408 | -2.09727E-01 | 3.08044E-01 | -1.62791E-01 | -3.40311E-01 | 4.45844E-01 | -4.62315E-02 |
| 5 | 1.97799 | -2.02496E-01 | 2.06654E-01 | -2.44818E-01 | 7.25977E-02 | -1.88031E-02 | 2.34562E-02 |
| 6 | 240.506 | -7.56867E-02 | 6.60201E-03 | 5.55997E-02 | -3.25325E-02 | 2.0038E-02 | -4.6046E-03 |
| 7 | 6.36991 | -8.52244E-02 | 1.58712E-02 | -7.58848E-03 | 1.21813E-02 | 5.95033E-04 | 5.57775E-05 |
| 8 | 18.9992 | -9.06096E-02 | 2.60126E-02 | -1.72042E-02 | 1.10776E-03 | 9.73596E-04 | -2.66096E-04 |
| 9 | -3.53695 | -7.76829E-02 | 3.21903E-02 | -1.20811E-02 | 9.08862E-04 | 5.18028E-04 | -1.72111E-05 |
| 10 | -9.95677 | -3.87547E-02 | 3.07689E-03 | 1.70863E-03 | -2.13987E-04 | 8.87147E-06 | -1.5946E-06 |
| 11 | -14.936 | -4.05138E-02 | 5.30551E-03 | -8.19341E-04 | 2.77001E-05 | 5.35976E-06 | -2.8041E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.2 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.64 | mm | 0.0291 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.84 | mm | 0.0547 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 17.5 | mm | 0.14 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.65 | mm | 0.0132 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.39 | mm | 0.0111 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
