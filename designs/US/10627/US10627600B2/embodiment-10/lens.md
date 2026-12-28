# Miniature camera lens, 7 elements, 4.67 mm, f/1.55

- lens: US10627600B2/embodiment-10
- source: US10627600B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.67
- f_number: 1.55
- half_field_deg: 42.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens system,
image capturing unit and electronic device". It has 7 elements and 14 aspheric surfaces. The focal
length is 4.67 mm at f/1.55, with a half field of 42.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.251 | 0.356 | 1.545 / 56.1 | element 1, asphere |
| 2 | 7.106 | -0.069 | air | asphere |
| 3 | infinity | 0.367 | air | stop |
| 4 | 5.129 | 0.746 | 1.544 / 56 | element 2, asphere |
| 5 | -4.453 | 0.02 | air | asphere |
| 6 | 6.15 | 0.259 | 1.639 / 23.2 | element 3, asphere |
| 7 | 2.601 | 0.855 | air | asphere |
| 8 | 16.356 | 0.332 | 1.688 / 18.7 | element 4, asphere |
| 9 | 6.783 | 0.101 | air | asphere |
| 10 | -6.477 | 0.736 | 1.544 / 56 | element 5, asphere |
| 11 | -2.097 | 0.02 | air | asphere |
| 12 | 3.034 | 0.696 | 1.544 / 56 | element 6, asphere |
| 13 | 2.987 | 1.075 | air | asphere |
| 14 | -29.828 | 0.319 | 1.544 / 56 | element 7, asphere |
| 15 | 2.867 | 0.5 | air | asphere |
| 16 | infinity | 0.145 | 1.517 / 64.2 |  |
| 17 | infinity | 0.11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -4.1439 | -3.0608E-02 | -5.3955E-03 | -4.6425E-03 | 3.0873E-03 | -4.1775E-04 | 0 | 0 |
| 2 | -25.905 | -4.0059E-02 | -1.4047E-02 | 8.8689E-03 | -1.492E-03 | 1.193E-04 | 0 | 0 |
| 4 | 4.8721 | -1.2351E-02 | -1.3077E-02 | 1.1978E-02 | -3.1136E-03 | 1.4974E-04 | 0 | 0 |
| 5 | -44.123 | -3.0973E-02 | 2.293E-03 | 1.0483E-03 | -5.3118E-04 | 3.0707E-05 | 0 | 0 |
| 6 | -0.59824 | -7.7867E-02 | 2.5736E-02 | -1.1944E-02 | 2.9195E-03 | -2.091E-04 | 0 | 0 |
| 7 | -0.4829 | -1.0953E-01 | 6.4711E-02 | -4.0644E-02 | 1.5187E-02 | -3.1642E-03 | 2.6829E-04 | 0 |
| 8 | 70.052 | -8.951E-02 | 2.5695E-02 | -1.1661E-02 | 5.5146E-03 | -2.4634E-03 | 4.065E-04 | 0 |
| 9 | 2.7943 | -1.2326E-01 | 6.2604E-02 | -2.9171E-02 | 9.2676E-03 | -1.9159E-03 | 1.8896E-04 | 0 |
| 10 | -24.857 | -3.0222E-02 | 6.4161E-02 | -4.7932E-02 | 1.9854E-02 | -4.6294E-03 | 5.8145E-04 | -3.132E-05 |
| 11 | -0.9701 | 5.3401E-02 | -3.2959E-02 | 1.9556E-02 | -9.1264E-03 | 2.8048E-03 | -4.3548E-04 | 2.5594E-05 |
| 12 | -24.499 | 1.1469E-01 | -1.2585E-01 | 8.56E-02 | -4.3985E-02 | 1.5795E-02 | -3.8095E-03 | 5.8685E-04 |
| 13 | -16.397 | 5.0717E-02 | -3.0087E-02 | 8.1997E-03 | -1.5818E-03 | 2.3103E-04 | -2.5618E-05 | 2.0154E-06 |
| 14 | -77.902 | -8.8182E-02 | 2.2284E-02 | -2.9985E-03 | 3.2743E-04 | -3.3299E-05 | 2.6832E-06 | -1.4135E-07 |
| 15 | -3.7066 | -7.291E-02 | 2.3066E-02 | -5.9068E-03 | 1.0596E-03 | -1.2122E-04 | 8.6304E-06 | -3.7042E-07 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | 0 | 0 |
| 12 | -5.2219E-05 | 2.0411E-06 |
| 13 | -9.6313E-08 | 2.0253E-09 |
| 14 | 4.1791E-09 | -5.2395E-11 |
| 15 | 8.784E-09 | -8.8586E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.67 | mm | 0.0187 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 18.6 | mm | 0.149 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.5 | mm | 0.051 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.27 | mm | 0.0582 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -17.09 | mm | 0.137 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.38 | mm | 0.043 | printed | TABLE-US-00027 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 84.12 | mm | 0.673 | printed | TABLE-US-00027 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -4.79 | mm | 0.0383 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
