# Wide-angle lens, 6 elements, 2.15 mm, f/2.22

- lens: US10175454B2/embodiment-1
- source: US10175454B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.15
- f_number: 2.22
- half_field_deg: 80
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN Precision Co., Ltd. from the patent "Photographing lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 2.15 mm at f/2.22, with a half field of 80 degrees.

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
- Half field: 80.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.146 | 3.077 | 1.755 / 45.6 | element 1, asphere |
| 2 | 4.312 | 4.866 | air | asphere |
| 3 | -5.576 | 2.955 | 1.614 / 26 | element 2, asphere |
| 4 | -4.919 | 2.378 | air | asphere |
| 5 | 6.611 | 2.565 | 1.544 / 56 | element 3, asphere |
| 6 | -3.092 | 0.02 | air | asphere |
| 7 | infinity | 0.162 | air | stop |
| 8 | 11.662 | 0.577 | 1.65 / 21.5 | element 4, asphere |
| 9 | 2.146 | 0.135 | air | asphere |
| 10 | 3.515 | 1.402 | 1.511 / 56.8 | element 5, asphere |
| 11 | -3.573 | 1.44 | air | asphere |
| 12 | 98.704 | 0.6 | 1.65 / 21.5 | element 6, asphere |
| 13 | 3.329 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.419 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1.3533 | 2.2489E-05 | 5.8681E-07 | -9.6776E-09 | 3.9938E-11 | 0 | 0 | 0 |
| 2 | 0.056818 | -5.3012E-04 | 4.5734E-05 | -8.3068E-07 | 2.436E-09 | 0 | 0 | 0 |
| 3 | -2.6533 | -1.8611E-03 | 1.9351E-04 | -2.1843E-05 | 1.1488E-06 | -2.1732E-08 | 0 | 0 |
| 4 | -4.2326 | -2.1119E-03 | 1.6309E-04 | -1.304E-05 | 6.2996E-07 | -1.1252E-08 | 0 | 0 |
| 5 | -20.828 | 8.2407E-03 | -2.0872E-03 | 3.3948E-04 | -4.1197E-05 | 0 | 0 | 0 |
| 6 | -20.424 | -4.8469E-02 | 5.3294E-02 | -4.3938E-02 | 2.1678E-02 | -5.8181E-03 | 6.5132E-04 | 0 |
| 8 | 72.839 | -4.8965E-02 | 4.1386E-02 | -4.9556E-02 | 2.8961E-02 | -8.1163E-03 | 0 | 0 |
| 9 | -2.508 | -8.4187E-02 | 1.0537E-01 | -8.6177E-02 | 4.2417E-02 | -1.3818E-02 | 2.1471E-03 | 0 |
| 10 | 1.5333 | -3.2064E-02 | 5.2568E-02 | -2.4857E-02 | 9.9452E-04 | 2.8544E-03 | -8.7852E-04 | 7.281E-05 |
| 11 | -6.5379 | -1.9314E-02 | 4.9475E-03 | 1.013E-02 | -1.1543E-02 | 6.4454E-03 | -1.4028E-03 | 8.5653E-05 |
| 12 | 99 | -1.1134E-01 | 3.0394E-02 | -1.2282E-02 | 6.411E-03 | -2.7492E-03 | 5.7974E-04 | -4.2797E-05 |
| 13 | -11.86 | -6.1832E-02 | 1.4254E-02 | -1.9651E-03 | 1.3821E-05 | 2.422E-05 | -2.8485E-06 | 1.4957E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.15 | mm | 0.0086 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.2 | mm | 0.0576 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 25.09 | mm | 0.201 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.27 | mm | 0.0342 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.14 | mm | 0.0331 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.72 | mm | 0.0298 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.31 | mm | 0.0425 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
