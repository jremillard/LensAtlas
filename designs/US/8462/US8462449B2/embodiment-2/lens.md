# Miniature camera lens, 3 elements, 4.35 mm, f/2.85

- lens: US8462449B2/embodiment-2
- source: US8462449B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.35
- f_number: 2.85
- half_field_deg: 37.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical lens assembly". It
has 3 elements and 6 aspheric surfaces. The focal length is 4.35 mm at f/2.85, with a half field of
37.4 degrees.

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
- Half field: 37.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.123 | air | stop |
| 2 | 1.88319 | 0.678 | 1.517 / 64.2 | element 1, asphere |
| 3 | -45.0489 | 0.727 | air | asphere |
| 4 | -0.53947 | 0.295 | 1.634 / 23.8 | element 2, asphere |
| 5 | -0.85014 | 0.067 | air | asphere |
| 6 | 2.97481 | 1.8 | 1.535 / 56.3 | element 3, asphere |
| 7 | -9.533 | 0.9 | air | asphere |
| 8 | infinity | 0.7 | 1.517 / 64.2 |  |
| 9 | infinity | 0.904 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -10.1405 | 1.55686E-01 | -1.92088E-01 | 1.11426E-01 | -1.265E-01 | 2.88333E-02 |
| 3 | 0 | -8.55294E-02 | -2.12825E-01 | 2.11752E-01 | -1.47332E-01 | 0 |
| 4 | -1.20993 | 8.76213E-02 | -5.54582E-02 | 4.01494E-01 | -8.56068E-02 | -1.90863E-01 |
| 5 | -1.37508 | -4.83843E-02 | 3.14696E-01 | -7.57069E-02 | 3.98389E-02 | -3.69277E-02 |
| 6 | -46.579 | -1.40148E-02 | 5.04555E-03 | -1.40177E-03 | 3.15619E-04 | -3.35871E-05 |
| 7 | -1 | -1.40928E-02 | 3.95746E-04 | 9.70806E-05 | -4.1995E-05 | 2.04656E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.35 | mm | 0.0174 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.52 | mm | 0.0282 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.69 | mm | 0.0295 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.46 | mm | 0.0357 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
