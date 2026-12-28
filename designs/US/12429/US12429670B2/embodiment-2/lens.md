# Infrared lens, 5 elements, 0.85 mm, f/1.35

- lens: US12429670B2/embodiment-2
- source: US12429670B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: infrared lens
- elements: 5
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 0.85
- f_number: 1.35
- half_field_deg: 67.5
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Image lens assembly, image capturing
unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length is 0.85 mm
at f/1.35, with a half field of 67.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 67.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.6885 | 0.55 | 1.57 / 28.3 | element 1, asphere |
| 2 | 1.3794 | 0.75 | air | asphere |
| 3 | 20.4686 | 0.55 | 1.553 / 37.4 | element 2, asphere |
| 4 | 3.8895 | 0.444 | air | asphere |
| 5 | infinity | 0.014 | air | stop |
| 6 | 6.5062 | 0.845 | 1.705 / 28.3 | element 3, asphere |
| 7 | -1.2 | 0.053 | air | asphere |
| 8 | infinity | -0.013 | air |  |
| 9 | 7.8699 | 0.488 | 1.526 / 55.9 | element 4, asphere |
| 10 | 4.7648 | 0.637 | air | asphere |
| 11 | 9.8806 | 0.571 | 1.634 / 20.4 | element 5, asphere |
| 12 | -1.9148 | 0.32 | air | asphere |
| 13 | infinity | 0.21 | 1.508 / 64.2 |  |
| 14 | infinity | 0.491 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1.07134 | 9.2564843E-02 | -4.7079476E-02 | 1.643864E-02 | -3.927495E-03 | 6.4350882E-04 | -6.7995774E-05 | 4.1179148E-06 |
| 2 | -0.418904 | -4.2459734E-02 | 1.239999E-01 | -3.5094938E-01 | 3.4616943E-01 | -1.9416513E-01 | 7.6586854E-02 | -2.2038003E-02 |
| 3 | 99 | -1.4410341E-01 | 3.7474745E-01 | -7.6345604E-01 | 1.1743207E+00 | -1.1058499E+00 | 5.6683803E-01 | -1.2415691E-01 |
| 4 | 15.1359 | 1.2055351E-01 | 1.2659283E+00 | -7.8984751E+00 | 4.5828777E+01 | -1.5944623E+02 | 3.3328907E+02 | -3.7192796E+02 |
| 6 | 8.70532 | -5.0568261E-02 | 1.0283856E-01 | -3.3365066E-01 | 9.8330503E-01 | -1.1497503E+00 | 4.7909776E-01 | 4.1835053E-02 |
| 7 | 0.307642 | 1.1090598E-01 | 2.6596424E-01 | -8.4771644E-01 | 1.4280312E+00 | -1.1579728E+00 | 4.0877402E-01 | 3.4756483E-02 |
| 9 | 28.5832 | -6.2110811E-02 | 8.4700147E-01 | -2.5363824E+00 | 5.4406477E+00 | -8.1566047E+00 | 8.031554E+00 | -4.5946796E+00 |
| 10 | -8.08566 | -3.2643711E-01 | 8.7515175E-01 | -2.7031294E+00 | 7.8089564E+00 | -1.5236204E+01 | 1.8277893E+01 | -1.2368572E+01 |
| 11 | 69.9002 | -3.7480356E-01 | 1.0349676E+00 | -9.7441761E+00 | 5.0084968E+01 | -1.5543239E+02 | 2.9339685E+02 | -3.3064324E+02 |
| 12 | -5.03643 | -1.2786503E-01 | 2.9387802E-01 | -1.6861324E+00 | 5.6588515E+00 | -1.1448692E+01 | 1.4024219E+01 | -1.0222621E+01 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -1.0729305E-07 | 0 |
| 2 | 3.5391841E-03 | 0 |
| 3 | 0 | 0 |
| 4 | 1.6667986E+02 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 9 | 1.1438384E+00 | 0 |
| 10 | 3.9195119E+00 | -2.9065839E-01 |
| 11 | 2.0373496E+02 | -5.2486749E+01 |
| 12 | 4.0733034E+00 | -6.7618882E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.85 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.9 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.79 | mm | 0.0703 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.5 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -24.28 | mm | 0.194 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.58 | mm | 0.0206 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
