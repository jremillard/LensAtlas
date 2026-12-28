# Miniature camera lens, 3 elements, 4.37 mm, f/2.95

- lens: US8462449B2/embodiment-4
- source: US8462449B2
- example: Embodiment 4, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.37
- f_number: 2.95
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical lens assembly". It
has 3 elements and 6 aspheric surfaces. The focal length is 4.37 mm at f/2.95, with a half field of
37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.13 | air | stop |
| 2 | 1.77207 | 0.607 | 1.487 / 70.4 | element 1, asphere |
| 3 | 12.8996 | 0.671 | air | asphere |
| 4 | -0.53365 | 0.288 | 1.634 / 23.8 | element 2, asphere |
| 5 | -0.82736 | 0.05 | air | asphere |
| 6 | 3.5549 | 1.1 | 1.544 / 55.9 | element 3, asphere |
| 7 | -4.8587 | 1.4 | air | asphere |
| 8 | infinity | 0.7 | 1.517 / 64.2 |  |
| 9 | infinity | 1.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -8.99058 | 1.6568E-01 | -1.7563E-01 | 1.33735E-01 | -1.00271E-01 | -2.37057E-02 |
| 3 | 131.889 | -7.55882E-02 | -2.07759E-01 | 1.96559E-01 | -1.96444E-01 | 0 |
| 4 | -1.22197 | 8.99769E-02 | -6.06304E-02 | 3.90195E-01 | -9.84879E-02 | -2.20814E-01 |
| 5 | -1.35553 | -4.97502E-02 | 3.14918E-01 | -7.53205E-02 | 3.9259E-02 | -3.76787E-02 |
| 6 | -73.8999 | -1.19814E-02 | 5.29529E-03 | -1.42514E-03 | 3.04293E-04 | -4.24574E-05 |
| 7 | -1 | -1.34324E-02 | 3.96181E-04 | 6.52057E-05 | -5.64498E-05 | -2.22587E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.37 | mm | 0.0175 | printed | TABLE-US-00010 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.14 | mm | 0.0331 | printed | TABLE-US-00010 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.83 | mm | 0.0306 | printed | TABLE-US-00010 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.95 | mm | 0.0316 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
