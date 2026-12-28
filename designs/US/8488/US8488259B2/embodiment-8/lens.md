# Miniature camera lens, 5 elements, 4.28 mm, f/2.85

- lens: US8488259B2/embodiment-8
- source: US8488259B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.28
- f_number: 2.85
- half_field_deg: 33.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 4.28 mm at f/2.85, with a
half field of 33.4 degrees.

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
- Half field: 33.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6906 | 0.521 | 1.544 / 55.9 | element 1, asphere |
| 2 | 13.5416 | 0.044 | air | asphere |
| 3 | infinity | 0.061 | air | stop |
| 4 | 3.3355 | 0.268 | 1.634 / 23.8 | element 2, asphere |
| 5 | 1.81987 | 0.201 | air | asphere |
| 6 | infinity | 0.293 | air |  |
| 7 | -17.4326 | 0.414 | 1.544 / 55.9 | element 3, asphere |
| 8 | -6.6454 | -0.172 | air | asphere |
| 9 | infinity | 0.73 | air |  |
| 10 | -3.4815 | 0.773 | 1.544 / 55.9 | element 4, asphere |
| 11 | -0.76394 | -0.843 | air | asphere |
| 12 | infinity | 1.015 | air |  |
| 13 | -2.23208 | 0.351 | 1.544 / 55.9 | element 5, asphere |
| 14 | 1.2911 | 0.4 | air | asphere |
| 15 | infinity | 0.3 | 1.517 / 64.2 |  |
| 16 | infinity | 0.782 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 1.01969 | -2.77284E-02 | 1.42037E-02 | -4.8246E-02 | 3.90653E-02 | -4.83806E-03 | -8.34533E-04 |
| 2 | -7.43546 | -6.77401E-02 | 2.05987E-01 | -3.16543E-01 | 3.90403E-01 | -2.19081E-01 | 5.63344E-02 |
| 4 | 11.961 | -2.12772E-01 | 3.29725E-01 | -5.37759E-01 | 6.67581E-01 | -6.24181E-01 | 2.11322E-01 |
| 5 | 2.61889 | -1.70066E-01 | 1.69138E-01 | -2.34664E-01 | 2.1311E-01 | -2.20657E-01 | 5.88417E-02 |
| 7 | 253.078 | -8.71528E-02 | 1.61808E-02 | -1.22079E-02 | 2.07558E-02 | -1.96562E-02 | 2.08425E-02 |
| 8 | 0.819022 | -9.77433E-02 | 3.18097E-02 | -4.72988E-02 | 1.97705E-02 | -4.50365E-03 | 2.94169E-03 |
| 10 | -20.666 | -1.95459E-01 | 1.12176E-01 | -5.58088E-02 | 5.44538E-03 | 9.41714E-05 | -5.36539E-04 |
| 11 | -3.56868 | -1.35173E-01 | 7.9306E-02 | -2.53671E-02 | 3.41726E-03 | 1.69566E-04 | -2.44271E-05 |
| 13 | -28.3365 | -1.71159E-02 | -3.26247E-03 | 2.17227E-03 | -1.81901E-04 | -1.3408E-05 | 1.70785E-06 |
| 14 | -11.3432 | -4.47457E-02 | 7.30888E-03 | -1.27973E-03 | 9.77894E-05 | 4.5853E-07 | -2.07833E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.28 | mm | 0.0171 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.5 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.78 | mm | 0.0542 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 19.47 | mm | 0.156 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.63 | mm | 0.013 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.45 | mm | 0.0116 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
