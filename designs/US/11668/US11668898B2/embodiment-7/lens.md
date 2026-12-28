# Wide-angle lens, 5 elements, 2.75 mm, f/2.23

- lens: US11668898B2/embodiment-7
- source: US11668898B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.75
- f_number: 2.23
- half_field_deg: 49.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Image lens assembly, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 2.75 mm at f/2.23, with a half field of 49.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 49.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.323 | air |  |
| 2 | infinity | -0.045 | air | stop |
| 3 | 2.204 | 0.429 | 1.545 / 56.1 | element 1, asphere |
| 4 | 9.194 | 0.01 | air | asphere |
| 5 | infinity | 0.178 | air |  |
| 6 | -77.738 | 0.568 | 1.545 / 56.1 | element 2, asphere |
| 7 | -1.769 | -0.31 | air | asphere |
| 8 | infinity | 0.623 | air |  |
| 9 | -0.594 | 0.25 | 1.669 / 19.5 | element 3, asphere |
| 10 | -1.164 | 0.03 | air | asphere |
| 11 | 1.628 | 0.618 | 1.566 / 37.4 | element 4, asphere |
| 12 | 200 | 0.216 | air | asphere |
| 13 | 1.101 | 0.414 | 1.534 / 55.9 | element 5, asphere |
| 14 | 0.828 | 0.468 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.419 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.49617 | -6.2152E-02 | -1.3236E-01 | 1.7683E-01 | -5.2984E-01 | 0 | 0 | 0 |
| 4 | 11.557 | -1.9493E-01 | -3.1337E-01 | 2.9483E-01 | -1.1329E+00 | 1.0335E+00 | 0 | 0 |
| 6 | -70.426 | -2.3349E-01 | -2.9696E-01 | -9.5374E-03 | -1.5793E+00 | 1.8684E+00 | 0 | 0 |
| 7 | 0.92614 | -1.1193E-01 | -3.4254E-01 | 7.2539E-01 | -2.2585E+00 | 4.5156E+00 | -4.2567E+00 | 1.4985E+00 |
| 9 | -0.93653 | 6.0116E-01 | -9.3103E-01 | -1.7956E+00 | 1.1641E+01 | -2.1265E+01 | 1.8933E+01 | -8.2779E+00 |
| 10 | -0.85734 | 1.6254E-01 | -7.8611E-01 | 1.6377E+00 | -2.012E+00 | 2.2589E+00 | -2.1138E+00 | 1.1576E+00 |
| 11 | -1.112 | -1.6296E-01 | 4.8686E-02 | -2.8157E-02 | -2.1166E-02 | 4.5356E-02 | -3.1266E-02 | 9.0227E-03 |
| 12 | 90 | 2.4201E-01 | -2.7816E-01 | 1.1701E-01 | 1.2036E-03 | -2.7236E-02 | 1.383E-02 | -3.2347E-03 |
| 13 | -1.0552 | -4.3708E-01 | 1.0473E-01 | 1.3058E-01 | -1.9696E-01 | 1.2043E-01 | -3.9533E-02 | 7.2837E-03 |
| 14 | -1.9045 | -3.7268E-01 | 2.981E-01 | -1.7608E-01 | 7.2609E-02 | -2.0796E-02 | 4.0878E-03 | -5.2638E-04 |

| surface | A18 | A20 |
|---|---|---|
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 9 | 1.4012E+00 | 0 |
| 10 | -2.5179E-01 | 0 |
| 11 | -8.7833E-04 | 0 |
| 12 | 3.6766E-04 | -1.6149E-05 |
| 13 | -7.1236E-04 | 2.8888E-05 |
| 14 | 3.9702E-05 | -1.315E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.75 | mm | 0.011 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.21 | mm | 0.0417 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.31 | mm | 0.0265 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.2 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.9 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -13.23 | mm | 0.106 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
