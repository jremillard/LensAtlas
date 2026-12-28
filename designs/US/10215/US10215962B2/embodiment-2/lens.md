# Wide-angle lens, 6 elements, 1.39 mm, f/2.05

- lens: US10215962B2/embodiment-2
- source: US10215962B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.39
- f_number: 2.05
- half_field_deg: 94.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN Precision Co., Ltd. from the patent "Optical imaging lens system, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 1.39 mm at f/2.05, with a half field of 94.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 94.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.658 | 0.8 | 1.545 / 56 | element 1, asphere |
| 2 | 0.835 | 2.339 | air | asphere |
| 3 | -9.801 | 0.626 | 1.66 / 20.4 | element 2, asphere |
| 4 | -5.149 | 0.247 | air | asphere |
| 5 | -3.337 | 1.419 | 1.639 / 23.3 | element 3, asphere |
| 6 | -2.018 | -0.206 | air | asphere |
| 7 | infinity | 0.378 | air | stop |
| 8 | 4.439 | 1.457 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.523 | 0.035 | air | asphere |
| 10 | -1.164 | 0.58 | 1.66 / 20.4 | element 5, asphere |
| 11 | 18.452 | 0.08 | air | asphere |
| 12 | 1.999 | 2.346 | 1.544 / 55.9 | element 6, asphere |
| 13 | -3.837 | 0.946 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.538 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -6.0385 | -3.9619E-03 | 2.8785E-04 | -7.8539E-06 | 8.5236E-08 | 0 | 0 | 0 |
| 2 | -1.0675 | 1.8247E-02 | 2.9177E-02 | -5.9018E-03 | 0 | 0 | 0 | 0 |
| 3 | 19.867 | -1.2007E-02 | -1.6987E-02 | 6.2015E-03 | 2.792E-03 | -9.3763E-04 | -5.2374E-06 | 0 |
| 4 | -6.667 | 3.5086E-02 | -4.6281E-02 | 6.1397E-02 | -4.3714E-02 | 1.7218E-02 | -7.1921E-04 | 0 |
| 5 | -26.244 | -5.1841E-02 | 4.7398E-02 | -8.557E-02 | 6.4952E-02 | -2.295E-02 | 0 | 0 |
| 6 | -8.0697 | -1.4821E-01 | 1.0938E-01 | -9.4372E-02 | 5.2344E-02 | -1.2634E-02 | 0 | 0 |
| 8 | -90 | 5.8156E-02 | -1.492E-01 | 1.7258E-01 | -1.1343E-01 | 2.9561E-02 | 0 | 0 |
| 9 | -0.45083 | -3.6309E-01 | 7.5131E-01 | -6.9602E-01 | 3.4306E-01 | -8.9659E-02 | 1.0127E-02 | 0 |
| 10 | -1.5262 | -9.813E-02 | 3.1536E-01 | -2.8602E-01 | 9.9256E-02 | -8.7764E-03 | -1.1213E-03 | 0 |
| 11 | -0.44458 | 1.1749E-01 | -1.1541E-01 | 7.4246E-02 | -3.3473E-02 | 9.3933E-03 | -1.4594E-03 | 9.5902E-05 |
| 12 | -9.0744 | 4.058E-03 | -2.2548E-03 | 2.5102E-03 | -1.1468E-03 | 2.7952E-04 | -3.628E-05 | 1.966E-06 |
| 13 | -4.9872 | -4.6698E-02 | 1.5672E-02 | -2.6099E-03 | -1.9762E-04 | 2.1584E-04 | -3.7361E-05 | 2.0433E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.39 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.64 | mm | 0.0211 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 15.6 | mm | 0.125 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.63 | mm | 0.045 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.28 | mm | 0.0182 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.64 | mm | 0.0131 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 2.82 | mm | 0.0226 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
