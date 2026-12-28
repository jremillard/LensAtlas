# Wide-angle lens, 6 elements, 2.14 mm, f/2.4

- lens: US10175454B2/embodiment-6
- source: US10175454B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.14
- f_number: 2.4
- half_field_deg: 98.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN Precision Co., Ltd. from the patent "Photographing lens assembly, image
capturing unit and electronic device". It has 6 elements and 10 aspheric surfaces. The focal length
is 2.14 mm at f/2.4, with a half field of 98.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 98.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.173 | 2.51 | 1.804 / 46.5 | element 1 |
| 2 | 3.728 | 4.218 | air |  |
| 3 | -6.372 | 3.8 | 1.639 / 23.5 | element 2, asphere |
| 4 | -5.477 | 2.712 | air | asphere |
| 5 | infinity | -0.151 | air | stop |
| 6 | 2.766 | 1.8 | 1.535 / 55.7 | element 3, asphere |
| 7 | -2.535 | 0.08 | air | asphere |
| 8 | -7.902 | 0.718 | 1.639 / 23.5 | element 4, asphere |
| 9 | 2.936 | 0.387 | air | asphere |
| 10 | -7.388 | 1.115 | 1.535 / 55.7 | element 5, asphere |
| 11 | -1.747 | 0.636 | air | asphere |
| 12 | -3.971 | 0.55 | 1.639 / 23.5 | element 6, asphere |
| 13 | 16.198 | 0.8 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.612 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -2.5573 | -2.4884E-03 | 5.1867E-05 | 1.7218E-06 | -8.7788E-08 | 0 | 0 |
| 4 | -0.40093 | 7.0752E-04 | 1.8356E-05 | -4.8022E-07 | 0 | 0 | 0 |
| 6 | -0.68626 | 1.4641E-03 | 3.271E-03 | -9.7552E-03 | 7.4727E-03 | -3.0934E-03 | 0 |
| 7 | 0.18609 | -9.0324E-04 | -2.7663E-02 | 2.4701E-02 | -1.2454E-02 | 2.1397E-03 | 0 |
| 8 | -89.112 | -7.9042E-02 | -1.7291E-02 | 9.461E-03 | 6.5752E-03 | -7.3413E-03 | 1.8922E-03 |
| 9 | -0.38239 | -1.2888E-02 | -3.9758E-03 | 1.6479E-03 | -7.2362E-05 | 0 | 0 |
| 10 | -90 | 5.8161E-03 | 4.671E-02 | -2.7001E-02 | 6.7683E-03 | -6.8677E-04 | 0 |
| 11 | -2.0708 | 1.7969E-02 | 2.4621E-03 | 4.9743E-03 | -1.5108E-03 | 1.0696E-04 | 0 |
| 12 | -14.566 | 1.147E-02 | -4.3964E-04 | -3.7745E-04 | 7.5023E-05 | -4.1965E-06 | 0 |
| 13 | -21.909 | -9.401E-03 | 1.6705E-03 | -3.3511E-04 | 3.5006E-05 | -1.5869E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.14 | mm | 0.00856 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.2 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 22.98 | mm | 0.184 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.8 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.27 | mm | 0.0262 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.94 | mm | 0.0395 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
