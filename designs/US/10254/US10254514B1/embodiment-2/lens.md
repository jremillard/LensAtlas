# Miniature camera lens, 7 elements, 3.81 mm, f/2.2

- lens: US10254514B1/embodiment-2
- source: US10254514B1
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.81
- f_number: 2.2
- half_field_deg: 38.38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
7 elements and 14 aspheric surfaces. The focal length is 3.81 mm at f/2.2, with a half field of
38.38 degrees.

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
- Half field: 38.38 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.04 | air | stop in the patent, stop |
| 2 | 1.5968 | 0.2 | 1.6713 / 19.24 | 1 in the patent, element 1, asphere |
| 3 | 1.2769 | 0.06 | air | 2 in the patent, asphere |
| 4 | 2.0972 | 0.438 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -20.3196 | 0.03 | air | 4 in the patent, asphere |
| 6 | 3.4251 | 0.205 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 2.9926 | 0.49 | air | 6 in the patent, asphere |
| 8 | 9.8873 | 0.358 | 1.9459 / 17.98 | 7 in the patent, element 4, asphere |
| 9 | 6.6209 | 0.318 | air | 8 in the patent, asphere |
| 10 | -3.0112 | 0.782 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -0.9165 | 0.02 | air | 10 in the patent, asphere |
| 12 | 32.51 | 0.205 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 9.2006 | 0.302 | air | 12 in the patent, asphere |
| 14 | 4.1645 | 0.497 | 1.8042 / 46.5 | 13 in the patent, element 7, asphere |
| 15 | 1.2594 | 0.672 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.17 | 15 in the patent |
| 17 | infinity | 0.5 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.76 | -1.2261E-01 | 1.5011E-01 | -2.19E-01 | -3.6003E-02 | 6.628E-02 | 9.1623E-02 | -6.923E-02 |
| 3 | -7.0769 | 5.1727E-02 | -1.0991E-01 | 1.0953E-01 | -3.0939E-01 | 8.6793E-02 | 2.0841E-01 | -1.2159E-01 |
| 4 | -16.911 | 3.756E-02 | -3.1419E-02 | 2.212E-01 | -1.0082E-01 | -1.0782E-01 | 1.554E-01 | -5.7774E-02 |
| 5 | -14.92 | -6.8991E-02 | 3.0151E-02 | 3.8501E-02 | 1.4014E-01 | -3.4715E-02 | 8.5706E-02 | -1.3157E-01 |
| 6 | 0 | -3.5214E-02 | -1.0757E-01 | 3.3672E-02 | 4.0507E-02 | -1.4455E-02 | -9.4254E-02 | 5.4103E-02 |
| 7 | 0 | -2.8449E-02 | -5.8394E-02 | -7.2088E-02 | 1.0048E-01 | 1.5631E-02 | -1.4154E-01 | 9.4134E-02 |
| 8 | 56.773 | -1.3865E-01 | -7.527E-03 | -1.9578E-02 | 2.6087E-02 | 1.1731E-02 | -3.0223E-02 | 1.5275E-02 |
| 9 | -1.5249 | -1.0221E-01 | 1.4402E-03 | 3.4135E-03 | 1.3783E-03 | 1.9688E-03 | -1.4113E-03 | 3.9274E-04 |
| 10 | 1.3776 | 1.629E-02 | 2.165E-02 | -1.0099E-02 | -1.0295E-05 | 1.6016E-03 | 3.3244E-04 | -3.0971E-04 |
| 11 | -2.664 | -8.2815E-02 | 3.2562E-02 | -6.4745E-04 | -3.471E-04 | -5.7668E-05 | -8.674E-06 | 3.8105E-06 |
| 12 | 90.629 | -1.4226E-03 | -2.0333E-04 | -8.5166E-05 | -1.7414E-04 | 3.2586E-05 | 7.2666E-06 | -9.4057E-07 |
| 13 | 17.537 | -8.5126E-03 | -4.3431E-04 | -1.133E-04 | -3.4614E-06 | -1.1202E-08 | -1.3504E-07 | -8.6217E-08 |
| 14 | -16.464 | -2.773E-02 | 8.5025E-04 | -1.4724E-04 | -1.1569E-05 | -1.7501E-06 | -1.1535E-06 | -4.4834E-07 |
| 15 | -6.8486 | -2.9137E-02 | 3.7272E-03 | -4.7976E-04 | 3.4206E-05 | -3.2521E-06 | -5.0804E-08 | 2.2168E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.81 | mm | 0.0152 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -12.583 | mm | 0.101 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.504 | mm | 0.028 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -43.256 | mm | 0.346 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -22.167 | mm | 0.177 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.171 | mm | 0.0174 | printed | TABLE-US-00005 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -23.972 | mm | 0.192 | printed | TABLE-US-00005 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.421 | mm | 0.0194 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- **Doubtful value** `f_element3` (calculated -43.6054): printed -43.256 against -43.605 from the
  table, about 1% off on a high-dispersion element, as if f was computed at another wavelength than
  the d line.
- **Doubtful value** `f_element4` (calculated -22.3798): printed -22.167 against -22.380 from the
  table, about 1% off on a high-dispersion element, as if f was computed at another wavelength than
  the d line.
