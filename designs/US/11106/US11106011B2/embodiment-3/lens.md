# Miniature camera lens, 7 elements, 5.99 mm, f/1.78

- lens: US11106011B2/embodiment-3
- source: US11106011B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.99
- f_number: 1.78
- half_field_deg: 21.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens system,
imaging apparatus and electronic device". It has 7 elements and 14 aspheric surfaces. The focal
length is 5.99 mm at f/1.78, with a half field of 21.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.995 | 1.155 | 1.545 / 56 | element 1, asphere |
| 2 | -67.38 | 0.12 | air | asphere |
| 3 | -4.157 | 0.23 | 1.66 / 20.4 | element 2, asphere |
| 4 | 108.627 | 0.439 | air | asphere |
| 5 | infinity | -0.319 | air | stop |
| 6 | 2.717 | 0.369 | 1.535 / 56.3 | element 3, asphere |
| 7 | 3.507 | 0.456 | air | asphere |
| 8 | -24.308 | 0.303 | 1.669 / 19.4 | element 4, asphere |
| 9 | -17.296 | 0.5 | air | asphere |
| 10 | 16.547 | 0.24 | 1.65 / 21.5 | element 5, asphere |
| 11 | 18.969 | 0.425 | air | asphere |
| 12 | -5.944 | 0.257 | 1.559 / 40.4 | element 6, asphere |
| 13 | 2.661 | 0.078 | air | asphere |
| 14 | 2.278 | 0.383 | 1.66 / 20.4 | element 7, asphere |
| 15 | 5.175 | 0.3 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.2 |  |
| 17 | infinity | 1.116 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.238 | 1.2991E-02 | 6.8654E-04 | 4.9266E-04 | -2.5856E-04 | -1.1765E-05 | 0 | 0 |
| 2 | -90 | 7.6529E-02 | -5.622E-02 | 1.9809E-02 | -3.5038E-03 | 2.3385E-04 | 0 | 0 |
| 3 | -36.044 | 2.4389E-01 | -2.0423E-01 | 9.5558E-02 | -2.2321E-02 | 2.0651E-03 | 0 | 0 |
| 4 | -60.26 | 2.5674E-01 | -9.0587E-02 | -7.5192E-02 | 8.6517E-02 | -2.133E-02 | 0 | 0 |
| 6 | -51.729 | 1.6779E-01 | -4.4542E-02 | -8.3189E-02 | 7.5965E-02 | -1.4848E-02 | -1.1883E-03 | 0 |
| 7 | -46.414 | 6.0349E-02 | 4.5544E-05 | -5.7471E-02 | 4.0871E-02 | -9.0353E-03 | 0 | 0 |
| 8 | 78.51 | 7.286E-03 | -5.1496E-03 | -4.7994E-03 | -1.9556E-03 | 8.1393E-04 | 0 | 0 |
| 9 | 90 | -9.8107E-03 | -5.2464E-03 | -6.0639E-03 | -1.0312E-03 | 7.7258E-05 | 0 | 0 |
| 10 | -72.955 | -1.9062E-01 | 1.6575E-01 | -3.921E-01 | 4.4297E-01 | -2.2809E-01 | 6.9248E-03 | 1.9877E-02 |
| 11 | 88.778 | -1.8949E-01 | 1.7148E-01 | -3.6239E-01 | 4.8765E-01 | -3.472E-01 | 1.1828E-01 | -1.4596E-02 |
| 12 | 15.434 | -1.5439E-01 | 8.0536E-02 | -1.2133E-01 | 1.7121E-01 | -1.0613E-01 | 2.2407E-02 | 3.9705E-06 |
| 13 | -90 | -1.0664E-01 | 5.466E-03 | 4.4982E-02 | -3.4097E-02 | 9.4675E-03 | -9.3212E-04 | 0 |
| 14 | -35.176 | -1.2809E-01 | 7.3526E-02 | -2.6095E-02 | 6.4102E-03 | -8.1754E-04 | 1.6551E-05 | 0 |
| 15 | 4.5922 | -1.6594E-01 | 1.0508E-01 | -5.8833E-02 | 2.409E-02 | -5.9823E-03 | 7.997E-04 | -4.4931E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.99 | mm | 0.024 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.58 | mm | 0.0286 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.06 | mm | 0.0485 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 19.39 | mm | 0.155 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 88.08 | mm | 0.705 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 191.76 | mm | 1.53 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.26 | mm | 0.0261 | printed | TABLE-US-00006 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 5.86 | mm | 0.0469 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
