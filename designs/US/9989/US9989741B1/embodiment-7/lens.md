# Miniature camera lens, 5 elements, 9.04 mm, f/2.65

- lens: US9989741B1/embodiment-7
- source: US9989741B1
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.04
- f_number: 2.65
- half_field_deg: 17.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 5 elements and 11 aspheric surfaces.
The focal length is 9.04 mm at f/2.65, with a half field of 17.8 degrees.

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
- Half field: 17.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.205 | air | stop, asphere |
| 2 | 5.396 | 2.156 | 1.544 / 55.9 | element 1, asphere |
| 3 | -5.024 | 0.05 | air | asphere |
| 4 | -4.336 | 1.063 | 1.639 / 23.5 | element 2, asphere |
| 5 | -11.775 | 0.092 | air | asphere |
| 6 | -100.909 | 0.48 | 1.544 / 55.9 | element 3, asphere |
| 7 | 5.333 | 0.346 | air | asphere |
| 8 | 2.241 | 1.745 | 1.544 / 55.9 | element 4, asphere |
| 9 | 3.297 | 0.427 | air | asphere |
| 10 | infinity | 0.643 | air |  |
| 11 | 5.726 | 0.423 | 1.544 / 55.9 | element 5, asphere |
| 12 | 3.352 | 1.2 | air | asphere |
| 13 | infinity | 0.3 | 1.517 / 64.2 |  |
| 14 | infinity | 1.578 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.2419 | -1.7224E-03 | -4.8706E-04 | -4.1739E-04 | 1.437E-04 | -4.1975E-05 | 5.3969E-06 | -2.9207E-07 |
| 2 | -2.9099 | -3.0554E-03 | -4.2463E-04 | -3.6597E-04 | 1.5156E-04 | -3.9411E-05 | 3.9072E-06 | 2.6251E-08 |
| 3 | 1.3026 | 1.6496E-02 | -1.5129E-02 | 2.9776E-03 | 1.3047E-03 | -7.5869E-04 | 1.5211E-04 | -1.2644E-05 |
| 4 | 1.4614 | 3.405E-02 | -1.6629E-02 | 4.3047E-03 | 4.2647E-04 | -4.8873E-04 | 1.2506E-04 | -1.3724E-05 |
| 5 | 37.857 | 2.936E-02 | -2.5092E-02 | 1.8237E-02 | -7.6634E-03 | 1.7168E-03 | -1.2983E-04 | -4.7854E-06 |
| 6 | 90 | 8.2452E-03 | -2.2605E-02 | 1.8204E-02 | -7.5469E-03 | 1.4974E-03 | -6.5026E-05 | -1.1849E-05 |
| 7 | -41.954 | -3.621E-02 | 8.108E-03 | -2.1425E-03 | 2.3297E-04 | 3.9693E-05 | -2.9516E-05 | 4.5258E-06 |
| 8 | -4.8874 | -1.0022E-02 | 3.2443E-03 | -3.8127E-03 | 1.5914E-03 | -4.0697E-04 | 4.6896E-05 | -9.9257E-07 |
| 9 | -1.8462 | -8.065E-04 | 2.5536E-03 | -1.5319E-03 | 3.9918E-04 | 1.1428E-05 | -1.3588E-05 | 4.7375E-06 |
| 11 | -37.163 | -7.1222E-02 | 1.0323E-02 | 1.7354E-04 | -5.6026E-04 | 9.9623E-05 | 6.6221E-06 | 9.8223E-07 |
| 12 | -11.031 | -6.2934E-02 | 1.4752E-02 | -2.5764E-03 | 4.8647E-05 | 9.7943E-05 | -2.1967E-05 | 1.8051E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.04 | mm | 0.0362 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.16 | mm | 0.0413 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -11.38 | mm | 0.091 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -9.3 | mm | 0.0744 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.13 | mm | 0.065 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -15.86 | mm | 0.127 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
