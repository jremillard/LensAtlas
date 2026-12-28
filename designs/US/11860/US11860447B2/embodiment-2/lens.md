# Camera lens, 5 elements, 10.47 mm, f/2.13

- lens: US11860447B2/embodiment-2
- source: US11860447B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.47
- f_number: 2.13
- half_field_deg: 13.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens assembly, imaging
apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length is
10.47 mm at f/2.13, with a half field of 13.7 degrees.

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
- Half field: 13.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.256 | air | stop |
| 2 | 2.703 | 2.006 | 1.545 / 56.1 | element 1, asphere |
| 3 | 468.362 | 0.067 | air | asphere |
| 4 | 15.061 | 0.259 | 1.686 / 18.4 | element 2, asphere |
| 5 | 5.635 | 2.423 | air | asphere |
| 6 | -9.506 | 0.503 | 1.544 / 56 | element 3, asphere |
| 7 | 5.366 | 0.071 | air | asphere |
| 8 | infinity | 0.595 | air |  |
| 9 | -13.181 | 0.254 | 1.686 / 18.4 | element 4, asphere |
| 10 | -15.664 | 0.617 | air | asphere |
| 11 | -5.282 | 0.96 | 1.705 / 17 | element 5, asphere |
| 12 | -4.687 | 0.43 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.422 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.37587 | -1.1139E-03 | 2.6434E-03 | -1.907E-03 | 7.9238E-04 | -1.8791E-04 | 2.406E-05 | -1.3079E-06 |
| 3 | 30.858 | -3.0904E-02 | 1.2023E-02 | 2.4167E-03 | -2.5192E-03 | 6.2408E-04 | -6.8323E-05 | 2.8609E-06 |
| 4 | -55.49 | -2.7508E-02 | 2.025E-03 | 1.3795E-02 | -7.5026E-03 | 1.6422E-03 | -1.6186E-04 | 5.8023E-06 |
| 5 | -17.191 | 1.1158E-02 | -1.2926E-02 | 1.504E-02 | -5.6817E-03 | 5.7041E-04 | 1.0213E-04 | -1.7816E-05 |
| 6 | 28.823 | 2.044E-03 | -1.9511E-01 | 4.1113E-01 | -5.05E-01 | 3.5421E-01 | -1.3182E-01 | 2.0074E-02 |
| 7 | -27.861 | -9.0472E-06 | -2.26E-02 | -6.1582E-03 | 1.9912E-02 | -1.2219E-02 | 2.3227E-03 | 0 |
| 9 | 41.257 | -1.7666E-01 | 5.1246E-01 | -9.102E-01 | 8.3885E-01 | -4.4367E-01 | 1.3297E-01 | -2.0449E-02 |
| 10 | 49.928 | -2.1321E-01 | 5.6913E-01 | -8.6416E-01 | 7.1744E-01 | -3.5085E-01 | 1.0087E-01 | -1.5641E-02 |
| 11 | -18.179 | -7.7482E-02 | -4.3847E-02 | 3.1348E-01 | -4.49E-01 | 3.3281E-01 | -1.4732E-01 | 4.0373E-02 |
| 12 | -11.628 | -7.0615E-02 | -3.1582E-02 | 1.3224E-01 | -1.4829E-01 | 1.0012E-01 | -4.6873E-02 | 1.557E-02 |

| surface | A18 | A20 | A22 | A24 |
|---|---|---|---|---|
| 2 | 0 | 0 | 0 | 0 |
| 3 | 0 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 | 0 |
| 5 | 0 | 0 | 0 | 0 |
| 6 | 0 | 0 | 0 | 0 |
| 7 | 0 | 0 | 0 | 0 |
| 9 | 1.216E-03 | 0 | 0 | 0 |
| 10 | 9.9996E-04 | 0 | 0 | 0 |
| 11 | -6.7182E-03 | 6.2144E-04 | -2.4464E-05 | 0 |
| 12 | -3.5626E-03 | 5.2759E-04 | -4.5136E-05 | 1.6855E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.47 | mm | 0.0419 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.98 | mm | 0.0398 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -13.27 | mm | 0.106 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.23 | mm | 0.0498 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -126.41 | mm | 1.01 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 35.39 | mm | 0.283 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
