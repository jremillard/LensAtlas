# Miniature camera lens, 5 elements, 5.35 mm, f/2.2

- lens: US10852514B2/embodiment-9
- source: US10852514B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 5.35
- f_number: 2.2
- half_field_deg: 39.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical system,
image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 5.35 mm at f/2.2, with a half field of 39.4 degrees.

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
- Half field: 39.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.375 | air | stop |
| 2 | 2.187 | 1.268 | 1.545 / 56.1 | element 1, asphere |
| 3 | -132.129 | 0.038 | air | asphere |
| 4 | -200 | 0.16 | 1.65 / 21.8 | element 2, asphere |
| 5 | 5.193 | 0.241 | air | asphere |
| 6 | infinity | 0.223 | air |  |
| 7 | 179.599 | 0.642 | 1.566 / 37.4 | element 3, asphere |
| 8 | 82.2 | 0.487 | air | asphere |
| 9 | 37.823 | 0.969 | 1.544 / 56 | element 4, asphere |
| 10 | -4.357 | 1.425 | air | asphere |
| 11 | -3.892 | 0.478 | 1.544 / 56 | element 5, asphere |
| 12 | 4.413 | 0.3 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.06 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.88617 | -1.0744E-02 | -3.64E-03 | 1.5342E-03 | -4.8276E-03 | 3.0158E-03 | -9.0588E-04 | 0 |
| 3 | -99 | -9.7891E-02 | 3.1895E-01 | -5.3777E-01 | 4.604E-01 | -1.9921E-01 | 3.4076E-02 | 0 |
| 4 | -99 | -1.1371E-01 | 4.2969E-01 | -7.0923E-01 | 6.0412E-01 | -2.5866E-01 | 4.3761E-02 | 0 |
| 5 | 1.9228 | -4.076E-02 | 1.9887E-01 | -3.2892E-01 | 3.1735E-01 | -1.7808E-01 | 5.6003E-02 | -7.5534E-03 |
| 7 | 23.691 | -5.6848E-02 | -9.6853E-03 | 7.3164E-02 | -1.354E-01 | 1.2135E-01 | -5.7692E-02 | 1.1529E-02 |
| 8 | 0 | -6.3592E-02 | 7.443E-03 | 8.3518E-03 | -1.6208E-02 | 1.1373E-02 | -4.1037E-03 | 6.2252E-04 |
| 9 | -87.968 | -3.3913E-02 | -1.0704E-02 | 3.4602E-03 | -9.7821E-07 | -5.0504E-04 | -1.1257E-05 | 1.458E-04 |
| 10 | -6.7331 | -1.0404E-02 | -7.4739E-03 | 7.8861E-04 | 1.6894E-03 | -1.2008E-03 | 4.3095E-04 | -8.4089E-05 |
| 11 | -1.0644 | -3.9534E-02 | 5.1454E-03 | 7.6578E-04 | -1.9549E-04 | 1.2289E-05 | 3.7661E-07 | -9.115E-08 |
| 12 | -0.11219 | -4.3393E-02 | 8.6539E-03 | -1.4314E-03 | 1.7394E-04 | -1.4692E-05 | 7.751E-07 | -2.1555E-08 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | -5.3722E-05 | 6.2618E-06 |
| 10 | 8.3389E-06 | -3.2991E-07 |
| 11 | 4.6831E-09 | -8.46E-11 |
| 12 | 1.9864E-10 | 1.4119E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.35 | mm | 0.0214 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.96 | mm | 0.0317 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.79 | mm | 0.0623 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -268.41 | mm | 2.15 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.24 | mm | 0.0579 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.73 | mm | 0.0298 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
