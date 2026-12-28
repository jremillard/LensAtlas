# Camera lens, 14 elements, 6.29 mm, f/2.06

- lens: US9575295B2/example-2
- source: US9575295B2
- example: Example 2, TABLE-US-00004 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.29
- f_number: 2.06
- half_field_deg: 41.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 14
elements and 10 aspheric surfaces. The focal length is 6.29 mm at f/2.06, with a half field of 41.2
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.9621 | 1.11 | 2.001 / 29.13 | element 1 |
| 2 | 29.6934 | 6.1001 | 1.59282 / 68.63 | element 2 |
| 3 | 779.6333 | 0.1 | air |  |
| 4 | 30.0913 | 4.3998 | 1.741 / 52.64 | element 3 |
| 5 | 119.0425 | 0.3998 | air |  |
| 6 | 72.5392 | 0.7 | 1.85135 / 40.1 | element 4, asphere |
| 7 | 6.3937 | 4.9998 | air | asphere |
| 8 | -16.6666 | 0.7 | 1.881 / 40.14 | element 5 |
| 9 | -621.1338 | 0.0998 | air |  |
| 10 | 29.8504 | 1.8966 | 1.95906 / 17.47 | element 6 |
| 11 | -55.4054 | 18.261 | air |  |
| 12 | infinity | 1.3 | air | stop |
| 13 | 8.9285 | 2.9292 | 1.68893 / 31.08 | element 7, asphere |
| 14 | 249.981 | 0.1 | air | asphere |
| 15 | 11.6708 | 2.5098 | 1.48749 / 70.23 | element 8 |
| 16 | 187.3073 | 0.5 | 2.00272 / 19.32 | element 9 |
| 17 | 9.4414 | 1.8786 | air |  |
| 18 | -15.3138 | 0.8 | 1.82115 / 24.06 | element 10, asphere |
| 19 | -17.4382 | 1.0002 | air | asphere |
| 20 | 13.6936 | 3.4641 | 1.497 / 81.54 | element 11 |
| 21 | -10.4064 | 2.354 | air |  |
| 22 | 95.9935 | 1.9498 | 1.58144 / 40.75 | element 12 |
| 23 | -19.2151 | 1.0002 | air |  |
| 24 | -6.9978 | 0.6998 | 1.8208 / 42.71 | element 13, asphere |
| 25 | 74.971 | 2 | air | asphere |
| 26 | 19.7664 | 2.7998 | 1.80139 / 45.45 | element 14, asphere |
| 27 | -30.1135 | 2 | air | asphere |
| 28 | infinity | 1.1 | 1.5168 / 64.2 |  |
| 29 | infinity | 1.1107 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | -9.5963046E-04 | 9.384282E-04 | -4.5761876E-04 | 1.249406E-04 | -1.727494E-05 | 1.5450801E-07 | 3.2572269E-07 |
| 7 | -0.21218797 | -1.2704633E-03 | 1.4199683E-03 | -9.1502674E-04 | 3.4818417E-04 | -7.3830388E-05 | 4.4025334E-06 | 1.7571927E-06 |
| 13 | 0 | 4.1859323E-05 | -1.7141904E-04 | 7.5865318E-05 | -4.3244795E-06 | -7.0371442E-06 | 1.9541726E-06 | 3.566975E-08 |
| 14 | 0 | -2.3875859E-05 | 3.1903866E-05 | -7.1004195E-05 | 2.8101099E-05 | 6.9337385E-07 | -2.1975961E-06 | 1.9627782E-07 |
| 18 | 0 | -4.1095145E-03 | 7.8027347E-03 | -8.249309E-03 | 4.7923155E-03 | -1.5052544E-03 | 1.8348527E-04 | 3.5730674E-05 |
| 19 | 0 | -2.9204586E-03 | 5.9894173E-03 | -5.8466148E-03 | 2.987493E-03 | -6.9747068E-04 | -1.9489495E-05 | 5.2136968E-05 |
| 24 | 0 | 4.5900528E-03 | -8.6530443E-04 | 8.2581089E-04 | -1.2957467E-03 | 8.7504971E-04 | -2.9519767E-04 | 4.3500065E-05 |
| 25 | 0 | 2.3779647E-03 | 2.417403E-03 | -2.9231537E-03 | 1.2891356E-03 | -1.6174392E-04 | -8.314773E-05 | 3.7006612E-05 |
| 26 | 0 | -8.4327569E-03 | 1.1467181E-02 | -7.233059E-03 | 2.3794166E-03 | -3.3806091E-04 | -2.5326055E-05 | 1.6697512E-05 |
| 27 | 0 | -1.0998849E-02 | 1.6191275E-02 | -1.0886633E-02 | 4.0290217E-03 | -7.9224585E-04 | 4.3695392E-05 | 1.436385E-05 |

| surface | A11 | A12 | A13 | A14 | A15 |
|---|---|---|---|---|---|
| 6 | -4.3541574E-08 | 8.1089188E-10 | 2.8858364E-10 | -2.6267433E-11 | 7.2378995E-13 |
| 7 | -4.3919896E-07 | 2.4603511E-08 | 4.2425946E-09 | -7.0605222E-10 | 3.0738363E-11 |
| 13 | -8.1306877E-08 | 6.7369865E-09 | 1.0481569E-09 | -1.3651217E-10 | 0 |
| 14 | 5.8455691E-08 | -7.617151E-09 | -5.9530142E-10 | 8.7727849E-11 | 0 |
| 18 | -1.7259717E-05 | 2.4591303E-06 | -4.5666897E-08 | -2.4514926E-08 | 2.0123073E-09 |
| 19 | -1.0951995E-05 | 7.4029304E-08 | 3.2050825E-07 | -5.1698046E-08 | 2.7569046E-09 |
| 24 | 2.39442E-06 | -1.966622E-06 | 2.9203065E-07 | -1.5439157E-08 | 0 |
| 25 | -3.5013009E-06 | -9.5792247E-07 | 2.5856047E-07 | -1.8046389E-08 | 0 |
| 26 | -2.0330643E-06 | -4.3838678E-08 | 3.2972973E-08 | -2.9874913E-09 | 9.0701265E-11 |
| 27 | -3.122459E-06 | 1.4907071E-07 | 2.2089049E-08 | -3.130143E-09 | 1.1722377E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.29 | mm | 0.0252 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
