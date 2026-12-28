# Camera lens, 4 elements, 13.49 mm, f/2.48

- lens: US12730281B2/embodiment-3
- source: US12730281B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 13.49
- f_number: 2.48
- half_field_deg: 16.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing system lens assembly,
image capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 13.49 mm at f/2.48, with a half field of 16.6 degrees.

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
- Half field: 16.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.43 | air | stop |
| 2 | 7.8861 | 1.166 | 1.806 / 40.7 | element 1, asphere |
| 3 | -9.2633 | 0.632 | air | asphere |
| 4 | -6.8379 | 0.3 | 1.544 / 56 | element 2, asphere |
| 5 | 21.3657 | 0.034 | air | asphere |
| 6 | 15.824 | 0.418 | 1.639 / 23.5 | element 3, asphere |
| 7 | 2.7707 | 0.496 | air | asphere |
| 8 | 7.7072 | 0.643 | 1.534 / 56 | element 4, asphere |
| 9 | -6.413 | -0.327 | air | asphere |
| 10 | infinity | 0.8 | air |  |
| 11 | infinity | 13.28 | 1.569 / 56.1 |  |
| 12 | infinity | 0.2 | air |  |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 1.233 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.66386 | -1.0315213E-03 | 1.8890023E-04 | 2.0831895E-05 | -1.8061725E-05 | 3.0749367E-06 | -1.6706092E-07 | 2.0288735E-10 |
| 3 | 5.7277 | -3.4007262E-03 | 4.023933E-03 | -1.2768161E-03 | 2.3216628E-04 | -2.4094318E-05 | 1.3624971E-06 | -3.4370831E-08 |
| 4 | 0.0128251 | -5.6507347E-02 | 5.7706585E-02 | -3.2225162E-02 | 1.1369306E-02 | -2.6380847E-03 | 4.0470451E-04 | -3.9819732E-05 |
| 5 | -69.1815 | -1.3774657E-02 | -2.5804281E-02 | 3.1587667E-02 | -1.6643073E-02 | 4.8979812E-03 | -8.4760479E-04 | 8.4167425E-05 |
| 6 | 0 | -2.5088066E-02 | -2.7548622E-02 | 3.6207813E-02 | -1.7940576E-02 | 4.7782948E-03 | -7.1261721E-04 | 5.4338754E-05 |
| 7 | -8.01088 | -5.5987107E-02 | 4.0657248E-02 | -1.9326595E-02 | 7.7105789E-03 | -2.5678979E-03 | 6.237389E-04 | -9.8212084E-05 |
| 8 | -44.2275 | -2.2277829E-02 | 1.1776364E-04 | 5.5423071E-03 | -4.4491114E-03 | 1.8806442E-03 | -4.9070297E-04 | 7.8925301E-05 |
| 9 | 5.28709 | 5.0164247E-04 | -3.60357E-03 | 4.466021E-03 | -2.9027464E-03 | 1.1442227E-03 | -2.7990283E-04 | 4.174968E-05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 2.2897638E-06 | -5.8706468E-08 |
| 5 | -4.2966727E-06 | 8.1562235E-08 |
| 6 | -1.3685934E-06 | -2.9767537E-08 |
| 7 | 8.8410538E-06 | -3.4425171E-07 |
| 8 | -6.975528E-06 | 2.5394317E-07 |
| 9 | -3.3594421E-06 | 1.0983395E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.49 | mm | 0.054 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.45 | mm | 0.0436 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.49 | mm | 0.0759 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.33 | mm | 0.0426 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.66 | mm | 0.0533 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
