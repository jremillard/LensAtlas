# Camera lens, 5 elements, 11.99 mm, f/2.65

- lens: US10288845B2/embodiment-7
- source: US10288845B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.99
- f_number: 2.65
- half_field_deg: 12.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN Precision Co., Ltd. from the patent "Image capturing lens system, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 11.99 mm at f/2.65, with a half field of 12.5 degrees.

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
- Half field: 12.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.868 | air | stop |
| 2 | 3.158 | 2.419 | 1.545 / 56 | element 1, asphere |
| 3 | -8.724 | 0.05 | air | asphere |
| 4 | -7.901 | 0.35 | 1.639 / 23.3 | element 2, asphere |
| 5 | 6.287 | 0.875 | air | asphere |
| 6 | -7.169 | 0.35 | 1.614 / 26 | element 3, asphere |
| 7 | -100 | 0.05 | air | asphere |
| 8 | 4.157 | 0.599 | 1.671 / 19.3 | element 4, asphere |
| 9 | 10.971 | 2.305 | air | asphere |
| 10 | -19.432 | 0.35 | 1.544 / 56 | element 5, asphere |
| 11 | 11.943 | 0.584 | air | asphere |
| 12 | infinity | 0.5 | air |  |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 2.144 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.20497 | -2.3163E-04 | 1.3299E-04 | -1.226E-04 | 2.8417E-05 | -3.5195E-06 | 0 | 0 |
| 3 | -7.635 | -2.3388E-03 | 4.4812E-03 | -1.8423E-03 | 2.8068E-04 | -1.5199E-05 | 0 | 0 |
| 4 | 4.5647 | 2.5381E-02 | -8.2169E-03 | 2.5528E-03 | -4.6718E-04 | 4.0948E-05 | 0 | 0 |
| 5 | -84.617 | 7.7248E-02 | -4.0452E-02 | 1.5026E-02 | -3.1587E-03 | 3.5156E-04 | 0 | 0 |
| 6 | 11.656 | 1.3984E-01 | -1.2489E-01 | 5.905E-02 | -1.8803E-02 | 4.094E-03 | -4.2394E-04 | 0 |
| 7 | 99 | 1.8735E-01 | -2.1946E-01 | 1.3386E-01 | -4.8671E-02 | 9.8759E-03 | -8.6269E-04 | 0 |
| 8 | 3.8365 | 1.6616E-02 | -7.7502E-02 | 7.1079E-02 | -3.0758E-02 | 6.5637E-03 | -5.828E-04 | 0 |
| 9 | 37.413 | -4.6476E-02 | 3.2623E-02 | -2.1183E-02 | 1.5394E-02 | -7.0767E-03 | 1.6485E-03 | -1.5751E-04 |
| 10 | 10.202 | -1.2104E-01 | 3.5279E-02 | -8.7582E-03 | -3.2975E-03 | 3.9263E-03 | -1.3808E-03 | 1.7146E-04 |
| 11 | -92.216 | -1.0754E-01 | 4.542E-02 | -2.1198E-02 | 7.5233E-03 | -1.6959E-03 | 1.983E-04 | -8.0242E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.99 | mm | 0.048 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.59 | mm | 0.0367 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.43 | mm | 0.0434 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -12.6 | mm | 0.101 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 9.63 | mm | 0.077 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -13.54 | mm | 0.108 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
