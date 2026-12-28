# Miniature camera lens, 6 elements, 3.44 mm, f/2

- lens: US9651759B2/embodiment-7
- source: US9651759B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.44
- f_number: 2
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing lens system,
image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 3.44 mm at f/2, with a half field of 40 degrees.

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
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.73 | 0.522 | 1.535 / 55.7 | element 1, asphere |
| 2 | -22.266 | 0.106 | air | asphere |
| 3 | infinity | 0.1 | air | stop |
| 4 | 2.743 | 0.513 | 1.544 / 55.9 | element 2, asphere |
| 5 | -4.507 | 0.1 | air | asphere |
| 6 | 2.313 | 0.18 | 1.64 / 23.3 | element 3, asphere |
| 7 | 1.316 | 0.558 | air | asphere |
| 8 | -6.832 | 0.473 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.72 | 0.254 | air | asphere |
| 10 | -1.021 | 0.446 | 1.661 / 20.4 | element 5, asphere |
| 11 | -1.429 | 0.132 | air | asphere |
| 12 | 1.154 | 0.564 | 1.544 / 55.9 | element 6, asphere |
| 13 | 0.848 | 0.7 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.194 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -90 | -7.0323E-02 | 1.1254E-02 | -3.4903E-02 | 4.9095E-02 | -2.3792E-02 | 3.4854E-03 | 0 |
| 2 | -80.831 | -1.375E-01 | 6.0854E-02 | 1.2836E-02 | -1.4779E-02 | 0 | 0 | 0 |
| 4 | -5.3686 | -5.0373E-02 | -2.975E-02 | 1.3016E-01 | -9.4092E-02 | 0 | 0 | 0 |
| 5 | -7.9993 | -1.0528E-01 | 1.1434E-01 | -5.6984E-02 | -4.9244E-02 | 6.7473E-02 | -3.6385E-02 | 0 |
| 6 | -30.756 | -1.3882E-01 | 1.8155E-01 | -1.8337E-02 | -1.2863E-01 | 6.1823E-02 | -4.4566E-05 | 0 |
| 7 | -8.5385 | 1.8332E-02 | -1.6457E-02 | 1.4282E-01 | -2.0036E-01 | 1.0421E-01 | -2.1189E-02 | 0 |
| 8 | 15.508 | -9.0103E-02 | -3.3832E-03 | -8.4255E-03 | -4.7458E-03 | 1.3369E-02 | 6.7531E-02 | -4.6265E-02 |
| 9 | 0.46558 | -3.2723E-02 | -2.3859E-02 | 2.6908E-02 | 3.1192E-02 | -6.7333E-03 | -1.1941E-03 | 0 |
| 10 | -5.7831 | -1.2404E-01 | -1.8293E-02 | 1.2734E-01 | -4.696E-02 | -8.469E-03 | 2.3847E-03 | 5.4088E-04 |
| 11 | -0.3162 | 8.4434E-02 | -3.8027E-02 | 1.2866E-02 | 1.0154E-02 | -1.7348E-03 | -2.309E-03 | 5.9141E-04 |
| 12 | -6.8539 | -1.6738E-01 | 6.4983E-02 | -3.9178E-02 | 2.0834E-02 | -5.9698E-03 | 8.23E-04 | -4.2732E-05 |
| 13 | -3.9331 | -8.4305E-02 | 3.2449E-02 | -1.0594E-02 | 2.3777E-03 | -3.6717E-04 | 3.3552E-05 | -1.2979E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.44 | mm | 0.0138 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 15.96 | mm | 0.128 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.21 | mm | 0.0257 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.14 | mm | 0.0411 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.09 | mm | 0.0327 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -9.6 | mm | 0.0768 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -16.76 | mm | 0.134 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
