# Miniature camera lens, 5 elements, 3.55 mm, f/2.4

- lens: US8611023B2/embodiment-1
- source: US8611023B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.55
- f_number: 2.4
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 3.55 mm at f/2.4, with a
half field of 32 degrees.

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
- Half field: 32.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.038 | air | stop |
| 2 | 1.92773 | 0.753 | 1.544 / 55.9 | element 1, asphere |
| 3 | -4.2137 | 0.149 | air | asphere |
| 4 | -11.4055 | 0.252 | 1.634 / 23.8 | element 2, asphere |
| 5 | 2.77934 | 0.265 | air | asphere |
| 6 | 5.1028 | 0.389 | 1.634 / 23.8 | element 3, asphere |
| 7 | 4.5657 | 0.142 | air | asphere |
| 8 | 15.7431 | 1.062 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.84288 | 0.221 | air | asphere |
| 10 | -3.6667 | 0.25 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.91358 | 0.6 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.304 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -10.9321 | 1.64303E-01 | -2.24666E-01 | 1.93191E-01 | -1.58293E-01 | 3.40938E-02 | -2.44535E-02 |
| 3 | -20 | -6.57932E-02 | -8.85165E-02 | 1.20674E-03 | 8.5358E-02 | -8.40824E-02 | 1.76471E-03 |
| 4 | -9.9056 | -6.2085E-02 | -1.29552E-01 | 3.58122E-01 | -6.91662E-01 | 8.26486E-01 | -3.89736E-01 |
| 5 | -9.77634 | -5.59155E-02 | -4.85931E-02 | 1.65626E-01 | -4.24748E-01 | 3.92203E-01 | -1.45061E-01 |
| 6 | -0.587543 | -1.72115E-01 | -1.2448E-01 | 2.93709E-01 | -3.88137E-01 | 1.73249E-01 | -1.15705E-03 |
| 7 | -1 | -1.49285E-01 | -7.86212E-02 | 1.2925E-01 | -6.37238E-02 | 4.75671E-02 | -1.02505E-02 |
| 8 | -1 | -3.93985E-02 | 5.60894E-02 | -2.13772E-01 | 3.01421E-01 | -1.73006E-01 | 3.56235E-02 |
| 9 | -4.61709 | -7.47507E-02 | 1.39587E-01 | -1.29519E-01 | 6.53366E-02 | -1.7095E-02 | 1.39077E-03 |
| 10 | 1.22506 | -1.9641E-02 | -5.99107E-02 | 3.35727E-02 | -8.23674E-03 | -1.8119E-03 | 9.60538E-04 |
| 11 | -7.6337 | -9.31878E-02 | 3.17037E-02 | -1.09974E-02 | 2.09754E-03 | -2.35096E-04 | 2.01072E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.55 | mm | 0.0142 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.54 | mm | 0.0203 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -95.16 | mm | 0.761 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.34 | mm | 0.0107 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
