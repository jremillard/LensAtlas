# Camera lens, 5 elements, 15.8 mm, f/3.52

- lens: US12436366B2/embodiment-7
- source: US12436366B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.8
- f_number: 3.52
- half_field_deg: 14.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens assembly,
image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 15.8 mm at f/3.52, with a half field of 14.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.58 | air |  |
| 2 | 4.8779 | 1.98 | 1.544 / 56 | element 1, asphere |
| 3 | -16.3496 | 0.04 | air | asphere |
| 4 | 47.7645 | 0.728 | 1.639 / 23.5 | element 2, asphere |
| 5 | 8.2913 | 0.196 | air | asphere |
| 6 | infinity | -0.04 | air | stop |
| 7 | 44.6987 | 0.55 | 1.566 / 37.4 | element 3, asphere |
| 8 | 7.7685 | 2.104 | air | asphere |
| 9 | -12.4844 | 0.508 | 1.686 / 18.4 | element 4, asphere |
| 10 | -10.9171 | -0.019 | air | asphere |
| 11 | infinity | 0.069 | air |  |
| 12 | 2.3588 | 0.584 | 1.566 / 37.4 | element 5, asphere |
| 13 | 2.2421 | 1 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 7.597 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.0176281 | -1.0862246E-03 | -9.8015026E-05 | 6.2508309E-06 | 2.5576705E-07 | 0 | 0 | 0 |
| 3 | 40.2388 | -2.7967723E-03 | 2.7653132E-03 | -7.1377361E-04 | 8.9132781E-05 | -3.7473065E-06 | 0 | 0 |
| 4 | 50.2682 | -3.3456485E-03 | 1.9628592E-03 | -5.6293076E-04 | -2.9789401E-05 | 1.8150826E-05 | -1.3409358E-06 | 0 |
| 5 | 5.10806 | -3.7139502E-04 | 8.3393268E-04 | -9.1602975E-04 | 1.9102501E-05 | 4.2735894E-05 | -5.4720873E-06 | 0 |
| 7 | 90 | -2.9042011E-03 | 1.9050304E-03 | -7.8588609E-04 | 3.7692912E-04 | -5.8379938E-05 | 2.4364364E-06 | 0 |
| 8 | -53.6681 | 6.7922856E-03 | -6.1070149E-03 | 2.7250766E-03 | -5.1180739E-04 | 6.7742607E-05 | -5.2180112E-06 | 0 |
| 9 | -55.8129 | 5.4752771E-02 | -4.0960666E-02 | 1.9949738E-02 | -7.765679E-03 | 1.9287398E-03 | -2.6166249E-04 | 1.398686E-05 |
| 10 | -43.6476 | 4.0207353E-02 | -3.2193778E-02 | 1.5783215E-02 | -6.3468484E-03 | 1.6612323E-03 | -2.3716034E-04 | 1.3628114E-05 |
| 12 | -4.03128 | -3.9342162E-02 | 4.9836766E-03 | 1.4383876E-03 | -1.5487283E-03 | 5.6309296E-04 | -9.1940865E-05 | 5.5068008E-06 |
| 13 | -6.94032 | -1.185576E-02 | -4.224028E-03 | 3.3752896E-03 | -1.2956188E-03 | 3.0489549E-04 | -3.9543144E-05 | 2.1031335E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.8 | mm | 0.0632 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.14 | mm | 0.0571 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -15.82 | mm | 0.127 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -16.7 | mm | 0.134 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 111.98 | mm | 0.896 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 98.98 | mm | 0.792 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
