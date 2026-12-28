# Miniature camera lens, 4 elements, 4.52 mm, f/2.77

- lens: US8503108B2/embodiment-1
- source: US8503108B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.52
- f_number: 2.77
- half_field_deg: 32.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 4.52 mm at f/2.77, with a
half field of 32.1 degrees.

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
- Half field: 32.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.18 | air | stop |
| 2 | 1.67278 | 0.682 | 1.544 / 55.9 | element 1, asphere |
| 3 | -8.0593 | 0.251 | air | asphere |
| 4 | -1.76465 | 0.473 | 1.634 / 23.8 | element 2, asphere |
| 5 | -3.3875 | 0.695 | air | asphere |
| 6 | -3.5469 | 0.798 | 1.53 / 55.8 | element 3, asphere |
| 7 | -1.23669 | 0.384 | air | asphere |
| 8 | -1.22091 | 0.887 | 1.53 / 55.8 | element 4, asphere |
| 9 | -150.4675 | 0.26 | air | asphere |
| 10 | infinity | 0.2 | 1.517 / 64.2 |  |
| 11 | infinity | 0.519 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.92576 | 1.49475E-02 | -9.92941E-03 | 1.52295E-02 | -4.12073E-02 | 8.56624E-09 |
| 3 | -8.40624 | -9.64762E-03 | -2.62043E-02 | -2.03315E-02 | -1.33917E-02 | 6.09986E-09 |
| 4 | -0.997923 | 1.91037E-01 | -1.22388E-01 | 3.66746E-02 | 1.00499E-02 | 6.14403E-09 |
| 5 | -0.0846317 | 2.10949E-01 | -3.00769E-02 | -4.02428E-02 | 4.82366E-02 | 1.70368E-03 |
| 6 | 2.53115 | -1.03713E-03 | -6.02191E-03 | 9.84694E-03 | -6.57267E-03 | -1.79854E-03 |
| 7 | -1.01438 | 2.30264E-02 | -2.29706E-02 | 3.4064E-02 | -8.39133E-03 | 7.53163E-05 |
| 8 | -0.952972 | 3.3156E-02 | 4.9219E-03 | 3.20074E-03 | -8.75061E-04 | -5.93557E-06 |
| 9 | 178.952 | -1.34436E-02 | -4.00758E-04 | -1.5015E-04 | 4.985E-06 | 3.2308E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.52 | mm | 0.0181 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.61 | mm | 0.0209 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.55 | mm | 0.0524 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.2 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.33 | mm | 0.0186 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
