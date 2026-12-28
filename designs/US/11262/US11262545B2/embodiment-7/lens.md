# Telephoto lens, 6 elements, 16.57 mm, f/4

- lens: US11262545B2/embodiment-7
- source: US11262545B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: telephoto lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.57
- f_number: 4
- half_field_deg: 8.5
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 16.57 mm at f/4, with a half field of 8.5 degrees.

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
- Half field: 8.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.69 | air |  |
| 2 | 3.912 | 2.1 | 1.544 / 56 | element 1, asphere |
| 3 | -45.677 | 0.168 | air | asphere |
| 4 | 7.925 | 0.356 | 1.693 / 33.7 | element 2, asphere |
| 5 | 2.539 | 0.349 | air | asphere |
| 6 | infinity | -0.243 | air | stop |
| 7 | 6.292 | 0.713 | 1.587 / 59.5 | element 3, asphere |
| 8 | -7.129 | 0.208 | air | asphere |
| 9 | -4.845 | 1.377 | 1.723 / 29.2 | element 4, asphere |
| 10 | 4.76 | 0.076 | air | asphere |
| 11 | 8.004 | 0.549 | 2.002 / 20.7 | element 5, asphere |
| 12 | -25.6 | 0.282 | air | asphere |
| 13 | 3.363 | 0.366 | 1.756 / 45.6 | element 6, asphere |
| 14 | 3.392 | 0.64 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 8.852 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.99825 | -2.8156E-04 | 1.0381E-04 | 6.202E-06 | -6.0094E-06 | 1.5015E-06 | -2.584E-07 | 2.0849E-08 |
| 3 | 10 | 2.3455E-02 | -9.1608E-04 | 9.9126E-04 | -4.8367E-04 | 8.2367E-05 | -1.095E-07 | -2.8326E-06 |
| 4 | 14.88 | -4.1065E-02 | 1.85E-02 | -7.6847E-03 | 1.6495E-03 | -1.7495E-04 | -5.6231E-06 | 1.2765E-06 |
| 5 | 0.64121 | -6.8362E-02 | 2.8664E-02 | -1.2873E-02 | 3.2506E-03 | -5.5918E-04 | 1.9346E-05 | 1.3355E-05 |
| 7 | 0 | 1.1764E-02 | 3.954E-03 | -1.0016E-03 | 3.0057E-05 | -1.4842E-04 | -2.1199E-06 | 8.1071E-06 |
| 8 | 0 | 5.9022E-03 | -8.1938E-03 | 4.3297E-03 | -5.5664E-04 | -2.0603E-04 | 2.1728E-05 | 4.2534E-06 |
| 9 | 0 | -3.2802E-03 | 2.6602E-03 | -4.271E-04 | 5.195E-04 | 3.8739E-05 | -1.0953E-04 | 2.5387E-05 |
| 10 | 0 | -3.8102E-03 | -1.6165E-03 | 3.318E-03 | -3.2859E-04 | -1.6992E-04 | -7.4283E-05 | 2.946E-05 |
| 11 | 11.819 | 4.5519E-02 | -5.0263E-02 | 3.9705E-02 | -1.5543E-02 | 2.6047E-03 | -1.1451E-04 | -3.039E-06 |
| 12 | -1 | 5.2152E-02 | -6.9758E-02 | 6.2372E-02 | -2.6634E-02 | 4.8579E-03 | -2.097E-04 | -1.0827E-05 |
| 13 | -14.4 | 4.0392E-03 | -7.8642E-02 | 6.8548E-02 | -2.8434E-02 | 4.6287E-03 | 5.1402E-06 | -3.9505E-05 |
| 14 | -7.4707 | -3.5686E-02 | -1.5809E-02 | 1.6446E-02 | -3.9222E-03 | -1.8231E-03 | 1.0701E-03 | -1.4779E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.57 | mm | 0.0663 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.72 | mm | 0.0538 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.54 | mm | 0.0443 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.81 | mm | 0.0465 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.14 | mm | 0.0251 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6.14 | mm | 0.0491 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 80.65 | mm | 0.645 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
