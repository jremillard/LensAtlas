# Miniature camera lens, 5 elements, 3.55 mm, f/2.1

- lens: US10852514B2/embodiment-7
- source: US10852514B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.55
- f_number: 2.1
- half_field_deg: 41.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical system,
image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 3.55 mm at f/2.1, with a half field of 41.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 350 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.274 | air | stop |
| 2 | 1.429 | 0.577 | 1.545 / 56.1 | element 1, asphere |
| 3 | 4.919 | 0.055 | air | asphere |
| 4 | 6.117 | 0.21 | 1.669 / 19.4 | element 2, asphere |
| 5 | 3.253 | 0.17 | air | asphere |
| 6 | infinity | 0.157 | air |  |
| 7 | -200 | 0.395 | 1.544 / 56 | element 3, asphere |
| 8 | -48.625 | 0.387 | air | asphere |
| 9 | 19.391 | 0.442 | 1.544 / 56 | element 4, asphere |
| 10 | -2.537 | 0.905 | air | asphere |
| 11 | -2.455 | 0.394 | 1.534 / 55.9 | element 5, asphere |
| 12 | 2.995 | 0.25 | air | asphere |
| 13 | infinity | 0.11 | 1.517 / 64.2 |  |
| 14 | infinity | 0.14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.87241 | -4.1193E-02 | -1.3638E-02 | -6.0694E-02 | -1.7714E-02 | 1.0249E-01 | -1.375E-01 | 0 |
| 3 | -3.345 | -2.8922E-01 | 3.3955E-01 | 6.4088E-01 | -2.736E+00 | 3.405E+00 | -1.5323E+00 | 0 |
| 4 | -70.627 | -2.982E-01 | 5.3461E-01 | 9.4852E-01 | -4.2181E+00 | 5.3943E+00 | -2.4156E+00 | 0 |
| 5 | 0.0039968 | -1.1503E-01 | 4.6014E-01 | -1.8345E-01 | 2.5206E-01 | -2.4875E+00 | 4.8489E+00 | -2.7735E+00 |
| 7 | 0 | -2.1415E-01 | -5.4606E-02 | 8.7537E-01 | -3.0693E+00 | 4.9461E+00 | -4.0351E+00 | 1.2942E+00 |
| 8 | 0 | -2.1666E-01 | 6.0984E-02 | 5.1488E-02 | -5.1635E-01 | 9.7368E-01 | -8.4828E-01 | 2.8873E-01 |
| 9 | 4.3569 | -5.14E-02 | -9.6376E-02 | 1.3659E-01 | -2.2941E-01 | 2.7025E-01 | -2.0831E-01 | 9.7345E-02 |
| 10 | -9.0871 | -2.6523E-02 | -6.631E-02 | 1.2167E-01 | -1.5847E-01 | 1.3064E-01 | -5.8498E-02 | 1.3398E-02 |
| 11 | -1 | -1.4414E-01 | 4.7808E-02 | 9.8638E-03 | -6.1548E-03 | 6.0402E-04 | 1.4699E-04 | -4.2155E-05 |
| 12 | -0.10029 | -1.4997E-01 | 6.6999E-02 | -2.5863E-02 | 7.2698E-03 | -1.3897E-03 | 1.6345E-04 | -9.99E-06 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | -2.4152E-02 | 2.4108E-03 |
| 10 | -1.3367E-03 | 2.7443E-05 |
| 11 | 3.9662E-06 | -1.3491E-07 |
| 12 | 1.7848E-07 | 5.2457E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.55 | mm | 0.0142 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.49 | mm | 0.0279 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.7 | mm | 0.0856 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 117.98 | mm | 0.944 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.15 | mm | 0.0332 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.47 | mm | 0.0198 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
