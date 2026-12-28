# Miniature camera lens, 6 elements, 5.17 mm, f/2.5

- lens: US9588318B2/embodiment-8
- source: US9588318B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.17
- f_number: 2.5
- half_field_deg: 37.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical
system, image capturing device and portable device". It has 6 elements and 12 aspheric surfaces. The
focal length is 5.17 mm at f/2.5, with a half field of 37.3 degrees.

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
- Half field: 37.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.123 | 0.703 | 1.544 / 55.9 | element 1, asphere |
| 2 | -104.783 | 0.053 | air | asphere |
| 3 | infinity | 0.047 | air | stop |
| 4 | 5.728 | 0.2 | 1.65 / 21.5 | element 2, asphere |
| 5 | 2.474 | 0.39 | air | asphere |
| 6 | 68.452 | 0.437 | 1.565 / 40 | element 3, asphere |
| 7 | -7.226 | 0.726 | air | asphere |
| 8 | 47.872 | 0.718 | 1.565 / 40 | element 4, asphere |
| 9 | 8.464 | 0.191 | air | asphere |
| 10 | 8.789 | 0.463 | 1.565 / 40 | element 5, asphere |
| 11 | 7.464 | 0.189 | air | asphere |
| 12 | 2.636 | 0.907 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.789 | 0.5 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.279 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.0462 | 1.2825E-02 | 1.7526E-03 | -6.3396E-03 | 1.4378E-02 | -1.6601E-02 | 9.5625E-03 | -2.306E-03 |
| 2 | -1 | -6.5407E-02 | 1.6138E-01 | -2.085E-01 | 1.5729E-01 | -6.402E-02 | 9.6046E-03 | 1.5589E-04 |
| 4 | -70.003 | -1.477E-01 | 3.4686E-01 | -4.6499E-01 | 3.9025E-01 | -1.8633E-01 | 3.7147E-02 | -3.0595E-12 |
| 5 | -24.025 | 3.4865E-02 | 2.6148E-02 | -4.2102E-02 | 4.5329E-02 | -3.1768E-02 | 9.6605E-03 | -1.2083E-10 |
| 6 | -90 | -4.2714E-02 | 4.0648E-02 | -9.8897E-02 | 1.3439E-01 | -1.1929E-01 | 5.4149E-02 | -9.3445E-03 |
| 7 | 5 | -3.4274E-02 | -1.8027E-02 | 4.1491E-02 | -7.9435E-02 | 6.9874E-02 | -3.3115E-02 | 6.4882E-03 |
| 8 | 1 | -4.1108E-02 | -2.5713E-03 | 1.276E-02 | -2.2126E-02 | 1.1494E-02 | -2.5791E-03 | 2.222E-06 |
| 9 | -2.0407 | -1.2277E-02 | -2.9421E-02 | 1.7285E-02 | -6.2456E-03 | 1.1389E-03 | -7.572E-05 | 9.4077E-08 |
| 10 | -1 | 8.581E-02 | -9.7907E-02 | 4.3341E-02 | -1.4166E-02 | 2.5707E-03 | -1.3898E-04 | -8.9715E-06 |
| 11 | -90 | 3.473E-02 | -2.0928E-02 | -1.6424E-03 | 2.5273E-03 | -5.5614E-04 | 5.1482E-05 | -1.8111E-06 |
| 12 | -2.3823 | -1.6296E-01 | 5.0167E-02 | -7.9995E-03 | 8.11E-04 | -5.7985E-05 | 2.8668E-06 | -7.2134E-08 |
| 13 | -5.027 | -5.7676E-02 | 1.2771E-02 | -1.616E-03 | 8.6799E-05 | -6.9483E-07 | 1.1223E-08 | -5.2112E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.17 | mm | 0.0207 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.83 | mm | 0.0306 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.86 | mm | 0.0549 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.59 | mm | 0.0927 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -18.32 | mm | 0.147 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -100.27 | mm | 0.802 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -16.6 | mm | 0.133 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
