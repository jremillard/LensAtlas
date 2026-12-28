# Miniature camera lens, 11 elements, 6.35 mm, f/1.85

- lens: US12554099B2/embodiment-1
- source: US12554099B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 11
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.35
- f_number: 1.85
- half_field_deg: 44.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens system,
image capturing unit and electronic device". It has 11 elements and 22 aspheric surfaces. The focal
length is 6.35 mm at f/1.85, with a half field of 44.1 degrees.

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
- Half field: 44.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.543 | air | stop |
| 2 | 2.88 | 0.304 | 1.566 / 37.4 | element 1, asphere |
| 3 | 2.977 | 0.065 | air | asphere |
| 4 | 3.281 | 0.823 | 1.544 / 56 | element 2, asphere |
| 5 | 40.287 | 0.03 | air | asphere |
| 6 | 45.989 | 0.301 | 1.614 / 26 | element 3, asphere |
| 7 | 9.431 | 0.383 | air | asphere |
| 8 | 27.922 | 0.32 | 1.686 / 18.4 | element 4, asphere |
| 9 | 13.2 | 0.05 | air | asphere |
| 10 | 103.229 | 0.391 | 1.65 / 21.8 | element 5, asphere |
| 11 | 33.403 | 0.05 | air | asphere |
| 12 | 31.381 | 0.745 | 1.544 / 56 | element 6, asphere |
| 13 | -8.069 | 0.06 | air | asphere |
| 14 | -6.561 | 0.321 | 1.544 / 56 | element 7, asphere |
| 15 | -15.619 | -0.331 | air | asphere |
| 16 | infinity | 0.372 | air |  |
| 17 | 21.545 | 0.483 | 1.544 / 56 | element 8, asphere |
| 18 | 155.666 | 0.315 | air | asphere |
| 19 | 13.462 | 0.44 | 1.566 / 37.4 | element 9, asphere |
| 20 | 8.276 | 0.112 | air | asphere |
| 21 | 2.399 | 0.592 | 1.544 / 56 | element 10, asphere |
| 22 | 3.905 | 1.564 | air | asphere |
| 23 | -9.233 | 0.5 | 1.544 / 56 | element 11, asphere |
| 24 | 6.985 | 0.3 | air | asphere |
| 25 | infinity | 0.21 | 1.517 / 64.2 |  |
| 26 | infinity | 0.18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.051058 | 5.8799E-03 | -8.4031E-03 | 6.0044E-03 | -1.9267E-03 | 2.0378E-04 | 0 | 0 |
| 3 | -0.024946 | 1.6518E-02 | -2.6482E-02 | 1.6673E-02 | -4.229E-03 | 3.516E-04 | 0 | 0 |
| 4 | -0.77148 | 1.846E-02 | -3.8066E-02 | 3.881E-02 | -2.3715E-02 | 9.2707E-03 | -1.994E-03 | 1.7342E-04 |
| 5 | 99 | -1.8802E-02 | -3.7932E-03 | 4.7613E-02 | -5.4101E-02 | 2.7436E-02 | -6.5635E-03 | 5.9973E-04 |
| 6 | 71.369 | -2.1642E-02 | 1.8767E-02 | 1.5759E-02 | -3.1141E-02 | 1.7902E-02 | -4.4313E-03 | 4.082E-04 |
| 7 | 3.4204 | -5.7701E-03 | 2.2464E-03 | 2.9714E-04 | -4.4084E-03 | 2.3683E-03 | -3.3725E-04 | 0 |
| 8 | 17.454 | -2.1487E-02 | -2.6349E-02 | 3.7268E-02 | -3.2426E-02 | 1.5362E-02 | -3.5024E-03 | 2.9747E-04 |
| 9 | 28.891 | 2.3264E-02 | -1.2416E-01 | 1.8049E-01 | -1.5795E-01 | 8.2259E-02 | -2.4463E-02 | 3.8299E-03 |
| 10 | 90.086 | 3.7239E-02 | -9.1224E-02 | 1.2431E-01 | -1.0499E-01 | 5.3084E-02 | -1.5472E-02 | 2.3918E-03 |
| 11 | 31.721 | -9.4173E-04 | 6.5001E-03 | -1.0091E-02 | 1.0002E-02 | -6.1196E-03 | 2.2721E-03 | -4.9814E-04 |
| 12 | 0 | -3.1004E-03 | 6.9087E-03 | -1.017E-02 | 9.7411E-03 | -5.7933E-03 | 2.0739E-03 | -4.3628E-04 |
| 13 | -0.22495 | -2.9042E-02 | 1.1508E-01 | -1.6915E-01 | 1.2456E-01 | -5.2311E-02 | 1.3077E-02 | -1.9156E-03 |
| 14 | -9.1467 | -5.6778E-02 | 2.0318E-01 | -2.8271E-01 | 2.0432E-01 | -8.6561E-02 | 2.2408E-02 | -3.4978E-03 |
| 15 | 37.022 | -4.5056E-02 | 1.3026E-01 | -1.5216E-01 | 9.4342E-02 | -3.5754E-02 | 8.5634E-03 | -1.2673E-03 |
| 17 | 27.77 | -2.6103E-02 | 5.2828E-02 | -5.6395E-02 | 3.1163E-02 | -1.0662E-02 | 2.2918E-03 | -2.9646E-04 |
| 18 | -1 | -8.6016E-03 | -5.9357E-03 | 3.8303E-03 | -1.136E-03 | 1.8924E-05 | 6.1372E-05 | -1.2878E-05 |
| 19 | -47.019 | 3.542E-02 | -2.2873E-02 | 3.899E-03 | 1.0368E-03 | -7.3948E-04 | 1.8086E-04 | -2.3183E-05 |
| 20 | -4.81 | 2.377E-02 | -2.3808E-02 | 8.2177E-03 | -1.7796E-03 | 2.3999E-04 | -1.9053E-05 | 8.1498E-07 |
| 21 | -1.1986 | -3.0509E-02 | 1.4436E-03 | -3.9213E-04 | 8.044E-05 | -1.0296E-05 | 9.6585E-07 | -5.4492E-08 |
| 22 | -8.3843 | -4.3547E-04 | -2.2401E-03 | -4.5585E-04 | 2.761E-04 | -5.1131E-05 | 5.0697E-06 | -2.8913E-07 |
| 23 | 1.3821 | -4.6921E-02 | 3.4155E-03 | 6.2691E-04 | -1.2142E-04 | 9.0123E-06 | -3.4734E-07 | 6.6209E-09 |
| 24 | -0.19329 | -2.122E-02 | -3.4045E-04 | 6.089E-04 | -9.857E-05 | 8.2204E-06 | -4.1063E-07 | 1.243E-08 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | -2.4489E-04 | 0 |
| 10 | -1.5181E-04 | 0 |
| 11 | 5.9279E-05 | -2.9581E-06 |
| 12 | 4.9843E-05 | -2.3826E-06 |
| 13 | 1.4991E-04 | -4.7196E-06 |
| 14 | 3.0263E-04 | -1.1128E-05 |
| 15 | 1.0573E-04 | -3.7837E-06 |
| 17 | 2.0938E-05 | -6.1819E-07 |
| 18 | 1.0386E-06 | -3.018E-08 |
| 19 | 1.5448E-06 | -4.2007E-08 |
| 20 | -1.5024E-08 | 3.6696E-11 |
| 21 | 1.5216E-09 | -1.575E-11 |
| 22 | 8.9473E-09 | -1.1638E-10 |
| 23 | -3.7402E-11 | -3.2738E-13 |
| 24 | -2.1073E-10 | 1.5334E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.35 | mm | 0.0254 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 73.17 | mm | 0.585 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.52 | mm | 0.0522 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -19.39 | mm | 0.155 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -36.82 | mm | 0.295 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -76.18 | mm | 0.609 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 11.88 | mm | 0.095 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -21.06 | mm | 0.168 | printed | TABLE-US-00001 or the text next to it |
| f_element8 | focal length of element 8 in air |  | 45.91 | mm | 0.367 | printed | TABLE-US-00001 or the text next to it |
| f_element9 | focal length of element 9 in air |  | -39.16 | mm | 0.313 | printed | TABLE-US-00001 or the text next to it |
| f_element10 | focal length of element 10 in air |  | 10.04 | mm | 0.0803 | printed | TABLE-US-00001 or the text next to it |
| f_element11 | focal length of element 11 in air |  | -7.23 | mm | 0.0578 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.1 deg | 6.02 | mm | 0.12 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
