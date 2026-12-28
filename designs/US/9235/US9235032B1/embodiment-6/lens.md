# Miniature camera lens, 6 elements, 4.67 mm, f/1.9

- lens: US9235032B1/embodiment-6
- source: US9235032B1
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.67
- f_number: 1.9
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens,
image capturing device and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 4.67 mm at f/1.9, with a half field of 39 degrees.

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
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.312 | air | stop |
| 2 | 2.281 | 0.865 | 1.535 / 56.3 | element 1, asphere |
| 3 | -60.899 | 0.099 | air | asphere |
| 4 | 17.618 | 0.26 | 1.634 / 23.8 | element 2, asphere |
| 5 | 3.359 | 0.452 | air | asphere |
| 6 | 10.939 | 0.661 | 1.535 / 56.3 | element 3, asphere |
| 7 | -11.231 | 0.571 | air | asphere |
| 8 | -3.19 | 0.76 | 1.535 / 56.3 | element 4, asphere |
| 9 | -1.502 | 0.05 | air | asphere |
| 10 | 11.272 | 0.585 | 1.583 / 30.2 | element 5, asphere |
| 11 | 5.458 | 0.481 | air | asphere |
| 12 | -35.193 | 0.36 | 1.535 / 55.7 | element 6, asphere |
| 13 | 2.393 | 0.56 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.145 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.2494 | 3.7477E-02 | -5.1663E-03 | 1.8766E-03 | -2.9941E-04 | 3.651E-04 | -3.8266E-04 | 0 |
| 3 | -10 | -3.5605E-03 | 2.4576E-02 | -2.4624E-02 | 4.5237E-03 | 1.1068E-05 | -3.5608E-05 | 0 |
| 4 | -10 | -3.6794E-02 | 7.246E-02 | -9.0002E-02 | 7.2351E-02 | -4.4981E-02 | 1.654E-02 | -2.3444E-03 |
| 5 | -15 | 1.1816E-02 | 3.2424E-02 | -3.1626E-02 | 1.2594E-02 | 1.136E-03 | -2.6535E-03 | 8.0491E-04 |
| 6 | -9.2121 | -3.7835E-02 | 2.3505E-03 | -1.2028E-02 | 5.1466E-03 | -2.091E-03 | 7.1265E-05 | 0 |
| 7 | -9.1979 | -3.5274E-02 | -1.2195E-03 | -4.1028E-03 | 3.3511E-04 | 2.8368E-05 | -1.7547E-05 | 0 |
| 8 | 1.5704 | -1.3714E-02 | 2.4149E-03 | 4.8514E-03 | -6.0802E-04 | -2.5653E-05 | -4.8723E-07 | 0 |
| 9 | -0.68944 | 4.4094E-02 | -2.3013E-02 | 1.3918E-02 | -2.5749E-03 | 1.3808E-04 | 4.1808E-07 | 0 |
| 10 | -7.7041 | -1.4684E-02 | -4.8968E-04 | 2.6387E-04 | -1.5154E-04 | -3.5822E-06 | 1.7822E-06 | 0 |
| 11 | -90 | 1.2061E-02 | -4.9723E-03 | 4.0559E-04 | -2.1133E-05 | 1.271E-06 | -6.5946E-08 | 0 |
| 12 | -4.6956 | -3.6307E-02 | 1.7122E-02 | -6.1595E-03 | 1.2713E-03 | -1.4379E-04 | 8.4843E-06 | -2.1204E-07 |
| 13 | -3.96 | -4.1773E-02 | 1.29E-02 | -3.3473E-03 | 5.8645E-04 | -6.8133E-05 | 5.0227E-06 | -2.0923E-07 |

| surface | A18 |
|---|---|
| 2 | 0 |
| 3 | 0 |
| 4 | 0 |
| 5 | 0 |
| 6 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |
| 12 | 0 |
| 13 | 3.6533E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.67 | mm | 0.0187 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.13 | mm | 0.033 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.59 | mm | 0.0527 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.47 | mm | 0.0838 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.59 | mm | 0.0367 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -18.83 | mm | 0.151 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.17 | mm | 0.0334 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
