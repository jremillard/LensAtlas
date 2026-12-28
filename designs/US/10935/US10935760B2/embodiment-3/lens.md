# Miniature camera lens, 7 elements, 4.45 mm, f/1.68

- lens: US10935760B2/embodiment-3
- source: US10935760B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.45
- f_number: 1.68
- half_field_deg: 40.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 7 elements and 14 aspheric surfaces. The focal length
is 4.45 mm at f/1.68, with a half field of 40.8 degrees.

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
- Half field: 40.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.394 | air | stop |
| 2 | 1.987 | 0.694 | 1.545 / 56.1 | element 1, asphere |
| 3 | 121.677 | 0.074 | air | asphere |
| 4 | -9.603 | 0.3 | 1.669 / 19.5 | element 2, asphere |
| 5 | 30.41 | 0.16 | air | asphere |
| 6 | 7.159 | 0.342 | 1.534 / 55.9 | element 3, asphere |
| 7 | 11.807 | 0.149 | air | asphere |
| 8 | infinity | 0.265 | air |  |
| 9 | -23.739 | 0.298 | 1.614 / 26 | element 4, asphere |
| 10 | 13.808 | 0.1 | air | asphere |
| 11 | 4.283 | 0.264 | 1.669 / 19.5 | element 5, asphere |
| 12 | 4.416 | 0.249 | air | asphere |
| 13 | 5.852 | 1.174 | 1.544 / 56 | element 6, asphere |
| 14 | -4.247 | 0.561 | air | asphere |
| 15 | -59.169 | 0.28 | 1.534 / 55.9 | element 7, asphere |
| 16 | 1.423 | 0.35 | air | asphere |
| 17 | infinity | 0.11 | 1.517 / 64.2 |  |
| 18 | infinity | 0.153 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.80689 | -3.2611E-04 | 3.1289E-02 | -6.3468E-02 | 6.2396E-02 | -3.2346E-02 | 5.7937E-03 | 0 |
| 3 | 0.0000000088926 | 1.2103E-02 | -2.5074E-02 | 1.1675E-03 | 4.5233E-03 | -1.6753E-03 | 0 | 0 |
| 4 | 26.476 | 5.2817E-02 | -5.6781E-02 | 4.5925E-02 | -2.4093E-02 | 1.3133E-02 | -3.0099E-03 | 0 |
| 5 | 89.999 | 3.3096E-02 | -5.3845E-02 | 3.8583E-02 | -4.3627E-03 | 0 | 0 | 0 |
| 6 | 2.8957 | 1.0576E-03 | -4.5101E-02 | 2.554E-02 | 4.4202E-03 | 0 | 0 | 0 |
| 7 | -90 | 1.8576E-02 | -3.9872E-02 | 3.7392E-02 | -4.0806E-02 | 2.9518E-02 | -8.4668E-03 | 0 |
| 9 | -90 | -4.6969E-02 | 3.1922E-02 | -1.2871E-01 | 1.3183E-01 | -9.4387E-02 | 2.5756E-02 | 0 |
| 10 | -90 | -1.9799E-01 | 2.7702E-01 | -3.8039E-01 | 2.8466E-01 | -1.2615E-01 | 2.5765E-02 | 0 |
| 11 | -90 | -1.5263E-01 | 6.8409E-02 | -1.8072E-02 | -8.5314E-03 | 1.0108E-02 | -2.6778E-03 | 0 |
| 12 | -31.614 | -8.6348E-02 | -1.3552E-02 | 4.8735E-02 | -2.5181E-02 | 5.2587E-03 | -3.2915E-04 | -2.1153E-05 |
| 13 | -12.782 | 1.7446E-02 | -4.8449E-02 | 2.9337E-02 | -9.0016E-03 | 3.0948E-04 | 4.7868E-04 | -1.1548E-04 |
| 14 | -53.074 | 5.9538E-03 | -1.7938E-03 | 3.6364E-03 | -2.546E-03 | 7.1554E-04 | -9.0294E-05 | 2.5272E-06 |
| 15 | 90 | -2.5331E-01 | 1.7007E-01 | -7.8029E-02 | 2.4927E-02 | -5.2066E-03 | 6.8665E-04 | -5.4929E-05 |
| 16 | -11.726 | -9.0783E-02 | 5.0948E-02 | -2.0349E-02 | 5.7618E-03 | -1.1852E-03 | 1.6604E-04 | -1.4443E-05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | 0 | 0 |
| 12 | 0 | 0 |
| 13 | 1.0769E-05 | -3.6886E-07 |
| 14 | 4.4885E-07 | -3.0101E-08 |
| 15 | 2.433E-06 | -4.5818E-08 |
| 16 | 6.9064E-07 | -1.3774E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.45 | mm | 0.0178 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.7 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.88 | mm | 0.087 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 33.21 | mm | 0.266 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -14.18 | mm | 0.113 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 118.3 | mm | 0.946 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 4.72 | mm | 0.0378 | printed | TABLE-US-00006 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.6 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
