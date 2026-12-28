# Miniature camera lens, 6 elements, 3.64 mm, f/2

- lens: US9405100B2/embodiment-2
- source: US9405100B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.64
- f_number: 2
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.64 mm at f/2, with a half
field of 39 degrees.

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
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.153 | 0.458 | 1.572 / 58.7 | element 1, asphere |
| 2 | 335.57 | 0.012 | air | asphere |
| 3 | infinity | 0.016 | air | stop |
| 4 | 2.155 | 0.24 | 1.634 / 23.8 | element 2, asphere |
| 5 | 1.418 | 0.337 | air | asphere |
| 6 | 5.467 | 0.329 | 1.544 / 55.9 | element 3, asphere |
| 7 | 3.508 | 0.105 | air | asphere |
| 8 | 10.749 | 0.491 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.949 | 0.3 | air | asphere |
| 10 | -0.76 | 0.285 | 1.634 / 23.8 | element 5, asphere |
| 11 | -1.214 | 0.084 | air | asphere |
| 12 | 1.725 | 1.268 | 1.535 / 56.3 | element 6, asphere |
| 13 | 1.736 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.395 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.24457 | -3.5922E-03 | 3.8748E-02 | -7.2214E-02 | 4.6314E-03 | 9.9599E-02 | -7.7512E-02 | 0 |
| 2 | -20 | -3.0418E-02 | 1.2918E-01 | -1.6441E-01 | 2.8122E-02 | 4.2875E-02 | -3.6527E-02 | 0 |
| 4 | -13.449 | -2.7734E-02 | 6.5777E-02 | -1.2333E-02 | -1.4011E-01 | 4.4865E-02 | 1.5158E-02 | 0 |
| 5 | -4.3098 | -2.1105E-02 | 3.872E-02 | 7.6934E-02 | -2.2788E-01 | 1.5329E-01 | -2.4257E-02 | 0 |
| 6 | -14.316 | -7.559E-02 | -4.3505E-02 | 3.662E-02 | 1.3003E-02 | -5.907E-11 | 0 | 0 |
| 7 | -10.637 | -7.4219E-02 | 4.1101E-02 | -8.3615E-02 | 1.1203E-02 | 1.5762E-03 | 0 | 0 |
| 8 | -20 | -8.1612E-02 | 3.7678E-02 | 2.9213E-02 | -7.4599E-02 | -4.2027E-02 | 1.1763E-01 | -4.847E-02 |
| 9 | 1.0656 | -2.9725E-02 | -1.3289E-03 | 2.3233E-02 | 3.7969E-02 | 1.7118E-03 | -6.082E-03 | 0 |
| 10 | -3.7586 | -4.8386E-02 | -2.1777E-02 | 1.2848E-01 | -5.0342E-02 | -1.2548E-02 | 4.0294E-03 | 1.3739E-03 |
| 11 | -0.84885 | 1.3364E-01 | -2.9464E-02 | 1.5336E-02 | 7.8336E-03 | -3.0509E-03 | -2.466E-03 | 7.9323E-04 |
| 12 | -20 | -1.2827E-01 | 7.0279E-02 | -4.1651E-02 | 2.0986E-02 | -5.9073E-03 | 8.2073E-04 | -4.436E-05 |
| 13 | -6.7333 | -4.993E-02 | 2.0733E-02 | -8.2814E-03 | 2.2581E-03 | -3.8625E-04 | 3.6257E-05 | -1.3893E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.64 | mm | 0.0146 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.79 | mm | 0.0303 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.49 | mm | 0.0599 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -19.12 | mm | 0.153 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.07 | mm | 0.0246 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.25 | mm | 0.034 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 12.39 | mm | 0.0991 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
