# Miniature camera lens, 6 elements, 6.61 mm, f/2.35

- lens: US9726857B2/embodiment-1
- source: US9726857B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.61
- f_number: 2.35
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing lens
assembly, image capturing device and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 6.61 mm at f/2.35, with a half field of 23 degrees.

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
- Half field: 23.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.34 | air | stop |
| 2 | 3.33 | 0.478 | 1.514 / 56.8 | element 1, asphere |
| 3 | 98.781 | 0.125 | air | asphere |
| 4 | 1.566 | 0.24 | 1.639 / 23.5 | element 2, asphere |
| 5 | 1.055 | 0.136 | air | asphere |
| 6 | 3.106 | 0.931 | 1.544 / 55.9 | element 3, asphere |
| 7 | -40.867 | 0.151 | air | asphere |
| 8 | 3.678 | 0.502 | 1.639 / 23.5 | element 4, asphere |
| 9 | 4.569 | 0.502 | air | asphere |
| 10 | -3.999 | 0.482 | 1.639 / 23.5 | element 5, asphere |
| 11 | -4.029 | 0.528 | air | asphere |
| 12 | -14.182 | 0.68 | 1.535 / 55.7 | element 6, asphere |
| 13 | 4.502 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 1.376 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 3.4923 | 3.0834E-02 | -8.02E-02 | 8.8754E-02 | -6.1718E-02 | 2.1671E-02 | -2.9876E-03 |
| 3 | -90 | 2.614E-02 | -2.5567E-02 | 2.5292E-02 | -1.5997E-02 | 5.0245E-03 | -2.7579E-04 |
| 4 | -6.3774 | -1.6394E-01 | 1.0936E-01 | -3.5261E-02 | 3.9652E-03 | 1.7848E-03 | -6.1482E-04 |
| 5 | -3.5499 | -1.3995E-01 | 1.1578E-01 | -4.3736E-02 | 1.1105E-02 | -2.7668E-03 | 2.6249E-04 |
| 6 | 0.81821 | 3.3134E-02 | -1.8676E-02 | 2.9275E-02 | -2.2565E-02 | 7.6815E-03 | -1.0763E-03 |
| 7 | 90 | 4.9508E-02 | 5.5933E-03 | -2.7465E-02 | 1.5461E-02 | -4.988E-03 | 6.7912E-04 |
| 8 | -2.5971 | -1.4601E-02 | 4.6484E-02 | -5.9632E-02 | 4.4888E-02 | -1.7382E-02 | 2.4484E-03 |
| 9 | -14.832 | -4.3637E-02 | 7.9441E-02 | -8.9278E-02 | 6.3478E-02 | -2.3873E-02 | 3.1987E-03 |
| 10 | 0.42223 | -4.6915E-03 | 1.1363E-01 | -1.5486E-01 | 9.4633E-02 | -3.8329E-02 | 7.34E-03 |
| 11 | -5.9107 | -2.1833E-03 | 9.7161E-02 | -8.655E-02 | 3.0844E-02 | -8.0901E-03 | 1.9784E-03 |
| 12 | 14.384 | -1.6731E-01 | 1.364E-01 | -1.4661E-01 | 1.0615E-01 | -4.8064E-02 | 8.9165E-03 |
| 13 | -66.561 | -5.3762E-02 | 5.3248E-03 | 2.8656E-03 | -2.4947E-03 | 6.5169E-04 | -5.939E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.61 | mm | 0.0264 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.7 | mm | 0.0536 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.19 | mm | 0.0495 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.34 | mm | 0.0427 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 24.21 | mm | 0.194 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 159.69 | mm | 1.28 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -6.31 | mm | 0.0505 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
