# Telephoto lens, 6 elements, 14.41 mm, f/3.45

- lens: US11391919B2/embodiment-4
- source: US11391919B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: telephoto lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.41
- f_number: 3.45
- half_field_deg: 9.8
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing unit and electronic device". It has 6 elements and 10 aspheric surfaces. The focal length
is 14.41 mm at f/3.45, with a half field of 9.8 degrees.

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
- Half field: 9.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.893 | air |  |
| 2 | 2.929 | 1.991 | 1.534 / 55.9 | element 1, asphere |
| 3 | 10.165 | 0.152 | air | asphere |
| 4 | 9.974 | 0.26 | 1.614 / 26 | element 2, asphere |
| 5 | 5.188 | 0.306 | air | asphere |
| 6 | infinity | 0.076 | air | stop |
| 7 | 16.7 | 0.286 | 1.584 / 28.2 | element 3, asphere |
| 8 | 2.465 | 0.067 | air | asphere |
| 9 | 3.382 | 1.178 | 1.589 / 61.3 | element 4 |
| 10 | -28.075 | 1.029 | air |  |
| 11 | -7.821 | 0.269 | 1.544 / 56 | element 5, asphere |
| 12 | 4.012 | 0.158 | air | asphere |
| 13 | infinity | -0.123 | air |  |
| 14 | 3.876 | 0.49 | 1.639 / 23.5 | element 6, asphere |
| 15 | 29.412 | 2 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.2 |  |
| 17 | infinity | 4.328 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.3964 | 1.8469E-03 | 3.8575E-04 | -1.5927E-06 | -1.7113E-05 | 1.2889E-05 | -2.8035E-06 | 2.534E-07 |
| 3 | 24.603 | 4.1573E-06 | 1.0863E-02 | -1.4996E-02 | 9.453E-03 | -3.2956E-03 | 6.1049E-04 | -4.7282E-05 |
| 4 | -71.929 | 1.6962E-02 | 6.8834E-03 | -1.9376E-02 | 1.479E-02 | -5.4807E-03 | 1.0039E-03 | -7.4965E-05 |
| 5 | 2.9741 | 1.1836E-02 | -3.7988E-04 | -1.0858E-02 | 1.0696E-02 | -4.1197E-03 | 7.6391E-04 | -7.008E-05 |
| 7 | 68.441 | -2.1696E-02 | 1.1176E-03 | -5.2492E-03 | 7.3149E-03 | -3.9796E-03 | 1.0659E-03 | -1.2046E-04 |
| 8 | -0.49962 | -2.8405E-02 | 1.8874E-03 | -4.2971E-03 | 6.3493E-03 | -4.2031E-03 | 1.3024E-03 | -1.5561E-04 |
| 11 | -14.045 | 1.5932E-02 | -8.3837E-02 | 3.6545E-02 | -1.0471E-02 | 1.1362E-04 | 1.197E-03 | -2.4731E-04 |
| 12 | -59.655 | 9.6634E-02 | -1.2338E-01 | 5.3004E-02 | -2.034E-02 | 1.0562E-02 | -3.8136E-03 | 5.5653E-04 |
| 14 | -43.082 | 1.7711E-02 | 2.7096E-03 | -2.7206E-02 | 3.1931E-02 | -1.4678E-02 | 2.924E-03 | -1.9432E-04 |
| 15 | -10.049 | -3.993E-02 | 2.2726E-02 | -1.1476E-02 | 1.4154E-02 | -6.4899E-03 | 9.6032E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.41 | mm | 0.0576 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.03 | mm | 0.0562 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -17.99 | mm | 0.144 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.99 | mm | 0.0399 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.2 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.84 | mm | 0.0387 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 6.94 | mm | 0.0555 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
