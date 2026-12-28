# Miniature camera lens, 5 elements, 4.36 mm, f/2.47

- lens: US12523849B2/example-4
- source: US12523849B2
- example: Example 4, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.36
- f_number: 2.47
- half_field_deg: 33.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Optical imaging lens
group". It has 5 elements and 10 aspheric surfaces. The focal length is 4.36 mm at f/2.47, with a
half field of 33.3 degrees.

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
- Half field: 33.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.26 | air | stop in the patent, stop |
| 2 | 1.6467 | 0.6002 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | -20.029 | 0.1069 | air | 2 in the patent, asphere |
| 4 | -4.8061 | 0.2959 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | -30 | 0.4202 | air | 4 in the patent, asphere |
| 6 | 15.9716 | 0.3072 | 1.67 / 20.4 | 5 in the patent, element 3, asphere |
| 7 | 6.3211 | 0.1521 | air | 6 in the patent, asphere |
| 8 | -6.8701 | 1.694 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | -2.2369 | 0.4609 | air | 8 in the patent, asphere |
| 10 | 7.2189 | 0.6161 | 1.54 / 55.8 | 9 in the patent, element 5, asphere |
| 11 | 1.4028 | 0.7801 | air | 10 in the patent, asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.5657 | 1.0907E-02 | -2.2412E-04 | -1.6837E-04 | -3.6577E-05 | -5.0834E-06 | -5.0391E-07 | 3.7614E-09 |
| 3 | -90 | -3.6535E-03 | -3.226E-04 | -3.2132E-04 | -1.6471E-05 | -1.2138E-04 | -8.1696E-05 | -3.2769E-05 |
| 4 | -24.756 | 3.7921E-03 | 2.5726E-03 | -1.3414E-04 | 1.1389E-04 | -1.0646E-04 | -6.4163E-05 | -3.0029E-05 |
| 5 | 90 | -7.2603E-03 | 3.1495E-04 | -3.8203E-04 | 5.0565E-05 | -2.1726E-05 | -4.7425E-06 | -2.7897E-06 |
| 6 | 90 | -1.301E-01 | 2.3882E-03 | -6.3214E-04 | -5.3113E-05 | -6.1863E-05 | -1.9156E-05 | -1.3484E-05 |
| 7 | -4.2959 | -1.0634E-01 | 1.8342E-02 | 9.9273E-04 | 3.3995E-04 | 2.9382E-05 | 9.3539E-06 | -1.3419E-05 |
| 8 | -90 | -7.0677E-02 | 1.132E-02 | 9.9246E-04 | 6.5629E-04 | 1.9069E-04 | -3.7528E-06 | -6.3136E-05 |
| 9 | -6.8222 | -9.1719E-03 | 3.7445E-02 | -1.3878E-02 | 1.6731E-03 | -5.8103E-04 | 2.5193E-04 | -6.9311E-05 |
| 10 | -9.3307 | -8.1295E-01 | 2.6531E-01 | -1.0474E-01 | 2.4538E-02 | -1.1802E-02 | 3.6528E-03 | -1.8184E-03 |
| 11 | -4.7569 | -8.8334E-01 | 1.5869E-01 | -7.1378E-02 | 2.2588E-02 | -1.1191E-02 | 4.3254E-03 | -2.0077E-03 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 4.2097E-08 | -1.0675E-08 |
| 3 | -7.1535E-06 | 7.7555E-08 |
| 4 | -9.2995E-06 | -1.66E-06 |
| 5 | -4.8042E-07 | -6.5213E-07 |
| 6 | -3.6461E-06 | -1.6678E-06 |
| 7 | -5.6644E-06 | -1.952E-06 |
| 8 | -3.2552E-05 | -9.8428E-06 |
| 9 | 6.1701E-06 | 5.6877E-07 |
| 10 | 5.645E-04 | -1.6619E-04 |
| 11 | 7.1033E-04 | -3.0007E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.36 | mm | 0.0174 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.81 | mm | 0.0225 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.63 | mm | 0.069 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -15.9 | mm | 0.127 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.38 | mm | 0.043 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.37 | mm | 0.027 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 33.3 deg | 3.01 | mm | 0.0602 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, focal length.
- The printed aspheric coefficients, used with the printed polynomial formula, do not let a chief
  ray through beyond about 14 degrees, so the off-axis behaviour of the patent's lens cannot be
  reproduced.
- **Doubtful value** `f` (calculated 4.30308): printed 4.36, the table with its two-decimal indices
  gives 4.303.
- **Doubtful value** `ih` (no ray gets through): printed 3.01; with the printed aspheric
  coefficients the chief ray is lost long before 33.3 degrees.
