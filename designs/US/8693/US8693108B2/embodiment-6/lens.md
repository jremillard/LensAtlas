# Miniature camera lens, 5 elements, 3.08 mm, f/2.18

- lens: US8693108B2/embodiment-6
- source: US8693108B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.08
- f_number: 2.18
- half_field_deg: 36.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.08 mm at f/2.18, with a half field
of 36.4 degrees.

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
- Half field: 36.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop |
| 2 | 1.418 | 0.531 | 1.53 / 55.8 | element 1, asphere |
| 3 | -73.673 | 0.277 | air | asphere |
| 4 | -0.948 | 0.23 | 1.632 / 23.4 | element 2, asphere |
| 5 | -1.659 | 0.063 | air | asphere |
| 6 | 1.911 | 0.3 | 1.53 / 55.8 | element 3, asphere |
| 7 | 11.676 | 0.417 | air | asphere |
| 8 | -1.024 | 0.473 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.733 | 0.259 | air | asphere |
| 10 | 8.821 | 0.346 | 1.53 / 55.8 | element 5, asphere |
| 11 | 1.053 | 0.4 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.378 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.4191 | 1.6351E-02 | 1.5369E-01 | -1.2196E+00 | 3.0161E+00 | -4.1809E+00 | 1.5688E+00 |
| 3 | -1 | -1.233E-01 | -3.1264E-01 | 4.3118E-01 | -1.5284E+00 | 2.1755E+00 | -1.187E+00 |
| 4 | -4.6306 | 7.1527E-02 | 9.9503E-03 | -6.4828E-01 | 7.7072E-01 | 8.295E-01 | -9.1025E-01 |
| 5 | -12.959 | 6.7473E-02 | 5.3419E-01 | -9.2329E-01 | -9.6467E-02 | 1.7698E+00 | -1.2478E+00 |
| 6 | -10.395 | -1.762E-01 | 3.8818E-01 | -1.6547E+00 | 4.3197E+00 | -7.1276E+00 | 4.116E+00 |
| 7 | 9.4365 | -1.2074E-01 | -3.4773E-01 | 1.2395E+00 | -1.8817E+00 | 9.3734E-01 | 4.7318E-02 |
| 8 | -1.2264 | 8.4549E-03 | -3.9659E-01 | 5.06E-01 | 9.49E-01 | -1.4865E+00 | 5.2213E-01 |
| 9 | -3.3115 | -3.5695E-01 | 5.4106E-01 | -9.6097E-01 | 1.398E+00 | -9.0168E-01 | 2.0265E-01 |
| 10 | 20.068 | -1.6325E-01 | -9.2973E-04 | 9.0174E-02 | -8.9432E-02 | 3.4995E-02 | -4.6687E-03 |
| 11 | -6.8619 | -1.6322E-01 | 1.2689E-01 | -8.3313E-02 | 3.2297E-02 | -7.127E-03 | 6.8734E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.08 | mm | 0.0123 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.63 | mm | 0.021 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.27 | mm | 0.0342 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.01 | mm | 0.0241 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.29 | mm | 0.0183 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
