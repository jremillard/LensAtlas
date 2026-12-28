# Wide-angle lens, 6 elements, 3.02 mm, f/1.63

- lens: US12613395B2/embodiment-6
- source: US12613395B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.02
- f_number: 1.63
- half_field_deg: 62.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Image lens assembly and image
apparatus". It has 6 elements and 12 aspheric surfaces. The focal length is 3.02 mm at f/1.63, with
a half field of 62.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 62.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.5684 | 0.7 | 1.693 / 53.2 | element 1, asphere |
| 2 | 3.9203 | 3.3 | air | asphere |
| 3 | 58.8766 | 0.7 | 1.693 / 53.2 | element 2, asphere |
| 4 | 5.4617 | 1.499 | air | asphere |
| 5 | 9.6259 | 4.2 | 1.821 / 24.1 | element 3, asphere |
| 6 | 26.4418 | 0.391 | air | asphere |
| 7 | infinity | 0.18 | air | stop |
| 8 | -32.9709 | 2.279 | 1.619 / 63.9 | element 4, asphere |
| 9 | -5.3551 | 0.934 | air | asphere |
| 10 | infinity | 0.921 | air |  |
| 11 | 5.5823 | 3.552 | 1.619 / 63.9 | element 5, asphere |
| 12 | -5.3737 | 0.119 | air | asphere |
| 13 | -4.3128 | 2.435 | 1.821 / 24.1 | element 6, asphere |
| 14 | -11.574 | 1.399 | air | asphere |
| 15 | infinity | 0.9 | 1.517 / 64.2 |  |
| 16 | infinity | 2.483 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 5.02863 | 8.5047E-04 | -5.03088E-05 | 1.47123E-06 | -2.11476E-08 | 1.19826E-10 |
| 2 | -1.25933 | 1.60811E-03 | 3.35012E-05 | -3.32058E-06 | 1.06216E-09 | 1.04702E-08 |
| 3 | 0 | 1.66394E-03 | -3.93375E-04 | 3.81201E-05 | -1.69631E-06 | 2.57924E-08 |
| 4 | 0.520485 | 6.54493E-03 | -6.37072E-04 | 8.47441E-05 | -7.31489E-06 | 4.8143E-07 |
| 5 | 1.88829 | 2.32648E-03 | -9.92208E-05 | 2.28829E-06 | -3.37111E-07 | 3.30472E-08 |
| 6 | 0 | 6.71712E-03 | 2.12281E-04 | 3.99017E-05 | -1.6003E-05 | 9.9629E-07 |
| 8 | 0 | 5.01872E-03 | 2.12946E-04 | -6.74401E-06 | -5.64343E-06 | 3.75481E-07 |
| 9 | 0.09063 | -1.65774E-03 | 1.26432E-04 | -4.16758E-06 | -9.82497E-07 | 6.3671E-08 |
| 11 | -1.13751 | -1.37942E-03 | 1.37837E-04 | -5.49154E-06 | -1.11425E-07 | -3.76722E-09 |
| 12 | -0.681165 | -4.27513E-03 | 7.45565E-04 | -4.93187E-05 | 1.50618E-06 | -9.72893E-09 |
| 13 | -1.51657 | 1.2427E-03 | 1.81852E-04 | -4.03423E-05 | 3.47741E-06 | -8.3716E-08 |
| 14 | -36.6925 | 3.6167E-03 | 1.9066E-04 | -4.41329E-05 | 2.99501E-06 | -4.29785E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.02 | mm | 0.0121 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.43 | mm | 0.0594 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.73 | mm | 0.0698 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 16.57 | mm | 0.133 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 10.02 | mm | 0.0802 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.05 | mm | 0.0404 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -9.86 | mm | 0.0789 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
