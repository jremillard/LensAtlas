# Camera lens, 4 elements, 13.49 mm, f/2.8

- lens: US12730281B2/embodiment-8
- source: US12730281B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 13.49
- f_number: 2.8
- half_field_deg: 16.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing system lens assembly,
image capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 13.49 mm at f/2.8, with a half field of 16.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.4 | air |  |
| 2 | 5.9833 | 1.187 | 1.806 / 40.7 | element 1, asphere |
| 3 | -8.0264 | 0.396 | air | asphere |
| 4 | -5.6013 | 0.34 | 1.544 / 56 | element 2, asphere |
| 5 | 29.916 | 0.071 | air | asphere |
| 6 | 12.4927 | 0.29 | 1.669 / 19.5 | element 3, asphere |
| 7 | 3.32 | 0.518 | air | asphere |
| 8 | -112.6412 | 0.475 | 1.534 / 56 | element 4, asphere |
| 9 | -7.1246 | -0.128 | air | asphere |
| 10 | infinity | 0.582 | air | stop |
| 11 | infinity | 14.42 | 1.697 / 55.5 |  |
| 12 | infinity | 0.1 | air |  |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.706 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.34761 | 3.2966278E-04 | 6.4353907E-04 | -4.2702657E-04 | 8.0195051E-05 | 2.1266018E-05 | -1.3667041E-05 | 2.7674286E-06 |
| 3 | 0.925294 | 1.4167576E-02 | -5.2965335E-03 | 7.0570671E-04 | 5.2995988E-04 | -3.1406987E-04 | 7.6305048E-05 | -9.6530403E-06 |
| 4 | -25.5612 | 6.6160055E-02 | -9.5631186E-02 | 6.8008694E-02 | -2.7122954E-02 | 5.2362405E-03 | 2.5715343E-04 | -4.1887044E-04 |
| 5 | 0 | 7.3581705E-02 | -7.079075E-02 | -3.9790576E-02 | 1.172631E-01 | -9.2738847E-02 | 3.7275344E-02 | -7.8346845E-03 |
| 6 | 0 | -5.183604E-02 | 1.3201692E-01 | -2.3512998E-01 | 2.4962113E-01 | -1.6148345E-01 | 6.5428705E-02 | -1.6711258E-02 |
| 7 | -4.03128 | -6.5189817E-02 | 1.3514419E-01 | -1.8863539E-01 | 1.7881526E-01 | -1.1777215E-01 | 5.4794074E-02 | -1.814867E-02 |
| 8 | 0 | -8.4197537E-03 | 1.2728407E-02 | -1.9905595E-02 | 8.3430814E-03 | 4.1743373E-03 | -5.6732141E-03 | 2.3646449E-03 |
| 9 | -3.66778 | 3.0616495E-05 | 7.2411889E-03 | -1.5377053E-02 | 1.2959763E-02 | -5.2903075E-03 | 8.2287501E-04 | 1.1859335E-04 |

| surface | A18 | A20 | A22 | A24 |
|---|---|---|---|---|
| 2 | -2.5719487E-07 | 9.2741741E-09 | 0 | 0 |
| 3 | 6.0855673E-07 | -1.4370101E-08 | 0 | 0 |
| 4 | 1.1038187E-04 | -1.4871845E-05 | 1.0560425E-06 | -3.1198167E-08 |
| 5 | 5.8743804E-04 | 7.9644765E-05 | -1.8989847E-05 | 1.084477E-06 |
| 6 | 2.6284305E-03 | -2.3769167E-04 | 1.055578E-05 | -1.5251409E-07 |
| 7 | 4.2124542E-03 | -6.4715303E-04 | 5.7994892E-05 | -2.2258797E-06 |
| 8 | -4.4937421E-04 | 3.294301E-05 | 0 | 0 |
| 9 | -5.7680311E-05 | 5.5384412E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.49 | mm | 0.054 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.42 | mm | 0.0354 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.64 | mm | 0.0691 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.85 | mm | 0.0548 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 14.21 | mm | 0.114 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
