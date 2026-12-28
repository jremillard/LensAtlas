# Miniature camera lens, 5 elements, 5.12 mm, f/2.66

- lens: US10437017B2/embodiment-6
- source: US10437017B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.12
- f_number: 2.66
- half_field_deg: 29.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Photographing optical lens
system, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The
focal length is 5.12 mm at f/2.66, with a half field of 29.6 degrees.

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
- Half field: 29.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.392 | air | stop |
| 2 | 1.4 | 0.768 | 1.544 / 55.9 | element 1, asphere |
| 3 | -134.354 | 0.079 | air | asphere |
| 4 | -42.958 | 0.23 | 1.614 / 26 | element 2, asphere |
| 5 | 2.789 | 0.417 | air | asphere |
| 6 | -5.456 | 0.44 | 1.671 / 19.5 | element 3, asphere |
| 7 | -6.173 | 0.73 | air | asphere |
| 8 | 2.814 | 0.45 | 1.511 / 56.8 | element 4, asphere |
| 9 | 1.916 | 0.423 | air | asphere |
| 10 | 9.382 | 0.81 | 1.614 / 26 | element 5, asphere |
| 11 | 6.121 | 0.3 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.337 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.27646 | 1.5721E-02 | 1.5042E-02 | -5.5501E-03 | 1.4527E-02 | -2.1328E-03 | 0 | 0 |
| 3 | -99 | 5.8999E-03 | 1.1502E-01 | -1.4808E-01 | 1.3306E-01 | -1.0092E-01 | 0 | 0 |
| 4 | -90.014 | -3.9641E-02 | 3.0801E-01 | -4.7782E-01 | 4.2875E-01 | -2.3855E-01 | 0 | 0 |
| 5 | -9.851 | 2.8832E-03 | 3.9615E-01 | -1.0076E+00 | 2.0395E+00 | -2.1965E+00 | 1.006E+00 | 0 |
| 6 | -47.37 | -2.0451E-01 | 1.8247E-01 | -2.302E-01 | 5.1184E-01 | -4.7872E-01 | 1.4821E-01 | 0 |
| 7 | 13.885 | -1.4213E-01 | 2.1966E-01 | -2.9683E-01 | 4.1033E-01 | -2.5631E-01 | 5.9349E-02 | 0 |
| 8 | 0.12999 | -2.7016E-01 | 1.1158E-01 | -8.9483E-02 | 6.7144E-02 | -2.5716E-02 | 4.862E-03 | -3.7212E-04 |
| 9 | -9.4883 | -1.1916E-01 | 1.2467E-02 | 6.0514E-03 | -4.8221E-03 | 2.2228E-03 | -5.647E-04 | 5.4197E-05 |
| 10 | 9.4037 | -1.0175E-01 | 4.5359E-02 | -1.3479E-02 | 2.445E-03 | -1.9832E-04 | -9.5219E-06 | 2.1277E-06 |
| 11 | -38.168 | -6.5114E-02 | 1.5908E-02 | 2.9121E-03 | -2.8334E-03 | 7.0925E-04 | -8.0659E-05 | 3.5889E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.12 | mm | 0.0205 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.55 | mm | 0.0204 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.26 | mm | 0.0341 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -92.92 | mm | 0.743 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -14.16 | mm | 0.113 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -31.68 | mm | 0.253 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
