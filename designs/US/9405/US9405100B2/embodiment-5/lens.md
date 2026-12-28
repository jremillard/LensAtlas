# Miniature camera lens, 6 elements, 3.53 mm, f/2.28

- lens: US9405100B2/embodiment-5
- source: US9405100B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.53
- f_number: 2.28
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.53 mm at f/2.28, with a
half field of 38.5 degrees.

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
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.125 | air | stop |
| 2 | 2.098 | 0.412 | 1.57 / 57.5 | element 1, asphere |
| 3 | -9.769 | 0.04 | air | asphere |
| 4 | 3.157 | 0.23 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.611 | 0.236 | air | asphere |
| 6 | 7.409 | 0.439 | 1.544 / 55.9 | element 3, asphere |
| 7 | 6.642 | 0.167 | air | asphere |
| 8 | 72.487 | 0.354 | 1.544 / 55.9 | element 4, asphere |
| 9 | -2.019 | 0.292 | air | asphere |
| 10 | -0.951 | 0.28 | 1.633 / 23.4 | element 5, asphere |
| 11 | -1.369 | 0.199 | air | asphere |
| 12 | 1.577 | 0.803 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.134 | 0.6 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.029182 | -6.1716E-03 | -1.9011E-02 | 2.5131E-02 | -1.0473E-01 | 1.711E-01 | -1.4692E-01 | 0 |
| 3 | -40 | 3.7462E-03 | 9.0896E-02 | -2.106E-01 | 2.9488E-02 | 7.3654E-02 | -6.9236E-02 | 0 |
| 4 | -39.74 | -3.0152E-02 | 1.3569E-01 | -1.8667E-01 | -1.0551E-01 | 7.7073E-02 | 2.8732E-02 | 0 |
| 5 | -8.7375 | -2.1965E-02 | 2.8108E-02 | 7.4668E-02 | -3.2137E-01 | 2.6333E-01 | -4.5979E-02 | 0 |
| 6 | -0.24782 | -1.0134E-01 | -3.5725E-02 | 1.142E-01 | 1.2721E-02 | -1.9191E-02 | 0 | 0 |
| 7 | -10.194 | -1.0225E-01 | -7.1141E-03 | -7.4579E-02 | 2.1331E-02 | 1.2521E-02 | 0 | 0 |
| 8 | 0 | -1.1202E-01 | -1.0862E-02 | -2.6754E-03 | -8.2421E-02 | -1.8457E-02 | 1.839E-01 | -1.0137E-01 |
| 9 | 0.90561 | -3.1565E-02 | -2.2451E-02 | 3.7699E-02 | 5.9365E-02 | -4.3189E-03 | -7.3347E-03 | 0 |
| 10 | -5.5036 | -6.6246E-02 | -3.0597E-02 | 1.5841E-01 | -8.0997E-02 | -1.0397E-02 | 1.264E-02 | -2.8705E-03 |
| 11 | -0.71634 | 1.4768E-01 | -5.5223E-02 | 2.0759E-02 | 1.3723E-02 | -4.6091E-03 | -4.5883E-03 | 1.5255E-03 |
| 12 | -15.362 | -1.7629E-01 | 9.2042E-02 | -5.7974E-02 | 3.2714E-02 | -1.0165E-02 | 1.5483E-03 | -9.1738E-05 |
| 13 | -6.1704 | -7.4355E-02 | 3.0461E-02 | -1.2184E-02 | 3.5168E-03 | -6.6148E-04 | 6.9342E-05 | -2.9676E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.53 | mm | 0.0141 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.07 | mm | 0.0246 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.46 | mm | 0.0437 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -147.68 | mm | 1.18 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.62 | mm | 0.029 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.64 | mm | 0.0531 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -20.65 | mm | 0.165 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
