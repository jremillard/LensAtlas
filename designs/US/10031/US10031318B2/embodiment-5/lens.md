# Miniature camera lens, 6 elements, 6.48 mm, f/2.4

- lens: US10031318B2/embodiment-5
- source: US10031318B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.48
- f_number: 2.4
- half_field_deg: 21
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 6.48 mm at f/2.4, with a half field of 21 degrees.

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
- Half field: 21.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.604 | air | stop |
| 2 | 1.796 | 1.1 | 1.544 / 56 | element 1, asphere |
| 3 | -7.234 | 0.155 | air | asphere |
| 4 | 20.009 | 0.22 | 1.66 / 20.4 | element 2, asphere |
| 5 | 2.545 | 0.527 | air | asphere |
| 6 | 748.649 | 0.23 | 1.545 / 55.9 | element 3, asphere |
| 7 | 3.59 | 0.223 | air | asphere |
| 8 | 3.549 | 0.25 | 1.635 / 23.4 | element 4, asphere |
| 9 | 8.567 | 1.033 | air | asphere |
| 10 | -18.036 | 0.3 | 1.545 / 55.9 | element 5, asphere |
| 11 | 5.924 | 0.269 | air | asphere |
| 12 | 16.255 | 0.7 | 1.635 / 23.4 | element 6, asphere |
| 13 | 10.575 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.423 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.10527 | -3.0251E-03 | -1.0824E-03 | 3.4227E-05 | -2.4207E-04 | 0 | 0 | 0 |
| 3 | 23.549 | 3.7541E-02 | -3.2226E-03 | 6.7503E-04 | 8.8084E-04 | 0 | 0 | 0 |
| 4 | -35.874 | -6.9268E-02 | 8.9142E-02 | -5.7727E-02 | 2.8282E-02 | -7.4409E-03 | 0 | 0 |
| 5 | -6.4217 | -4.1031E-02 | 9.8495E-02 | -6.689E-02 | 5.8486E-02 | -1.8536E-02 | 0 | 0 |
| 6 | -90 | 4.4283E-02 | -3.3992E-02 | 6.6856E-02 | -6.3953E-02 | 5.3941E-02 | -2.0305E-02 | 0 |
| 7 | -18.101 | 3.131E-02 | -8.6299E-03 | 8.8587E-02 | -1.304E-01 | 1.019E-01 | -2.8955E-02 | 0 |
| 8 | 0.31751 | -1.1091E-01 | 6.801E-03 | 1.7209E-01 | -1.7417E-01 | 6.7451E-02 | -1.0923E-02 | 0 |
| 9 | 31.372 | -5.0703E-02 | -2.0185E-03 | 1.2113E-01 | -6.6737E-02 | -3.7011E-03 | 5.5253E-03 | 0 |
| 10 | 51.844 | -1.0298E-02 | -1.6727E-01 | 1.5683E-01 | -6.4102E-02 | 1.2765E-02 | -9.3407E-04 | -1.4479E-05 |
| 11 | 1.69 | 2.2854E-03 | -7.1562E-02 | 2.6021E-02 | -9.2101E-04 | -7.9655E-04 | 1.624E-06 | 1.8871E-05 |
| 12 | 27.17 | -1.2235E-01 | 2.0073E-01 | -1.8635E-01 | 8.681E-02 | -2.1667E-02 | 2.8006E-03 | -1.4788E-04 |
| 13 | -90 | -1.6561E-01 | 1.4232E-01 | -8.4171E-02 | 2.8778E-02 | -5.7442E-03 | 6.3145E-04 | -2.9459E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.48 | mm | 0.0259 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.76 | mm | 0.0221 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.44 | mm | 0.0355 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.62 | mm | 0.053 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 9.36 | mm | 0.0749 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -8.15 | mm | 0.0652 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -50.06 | mm | 0.4 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
