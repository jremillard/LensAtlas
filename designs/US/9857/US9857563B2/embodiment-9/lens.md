# Telephoto lens, 6 elements, 19.49 mm, f/2.22

- lens: US9857563B2/embodiment-9
- source: US9857563B2
- example: Embodiment 9, TABLE-US-00032 in text.md
- type: telephoto lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 19.49
- f_number: 2.22
- half_field_deg: 8.3
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Optical image system, image
capturing device and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 19.49 mm at f/2.22, with a half field of 8.3 degrees.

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
- Half field: 8.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.991 | air | stop |
| 2 | 8.826 | 3.116 | 1.544 / 55.9 | element 1, asphere |
| 3 | 13.095 | 0.05 | air | asphere |
| 4 | 15.734 | 2.892 | 1.555 / 44.3 | element 2, asphere |
| 5 | 11.031 | 0.495 | air | asphere |
| 6 | 28.496 | 0.537 | 1.602 / 28.8 | element 3, asphere |
| 7 | 8.857 | 0.05 | air | asphere |
| 8 | 6.496 | 3.42 | 1.544 / 56 | element 4, asphere |
| 9 | -7.844 | 0.05 | air | asphere |
| 10 | 8.566 | 2.336 | 1.603 / 28.6 | element 5, asphere |
| 11 | 2.961 | 2.505 | air | asphere |
| 12 | -22.756 | 2.093 | 1.66 / 20.4 | element 6, asphere |
| 13 | -11.682 | 2 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 3.525 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1.0814 | -1.5412E-04 | 1.0601E-05 | -1.4361E-06 | 3.8446E-08 | -2.6327E-10 |
| 3 | -0.31456 | -4.9747E-03 | 9.0216E-04 | -8.4216E-05 | 3.7589E-06 | -6.4124E-08 |
| 4 | 6.1668 | -5.0591E-03 | 9.0932E-04 | -8.1666E-05 | 3.6475E-06 | -6.3556E-08 |
| 5 | -1.7237 | -6.7407E-03 | 8.4307E-04 | -6.3731E-05 | 3.0349E-06 | -6.7557E-08 |
| 6 | 15.429 | -6.5057E-03 | 1.0391E-03 | -9.9668E-05 | 5.1567E-06 | -1.0942E-07 |
| 7 | -6.7844 | -3.9882E-04 | -8.5298E-05 | 2.1045E-05 | -1.1416E-06 | 1.6615E-08 |
| 8 | -8.8806 | 2.0527E-03 | -5.4329E-04 | 7.5276E-05 | -4.0665E-06 | 7.3555E-08 |
| 9 | -3.6285 | 4.3819E-03 | -8.2204E-04 | 7.5844E-05 | -3.5437E-06 | 6.4495E-08 |
| 10 | -12.388 | 4.6865E-03 | -9.858E-04 | 6.4957E-05 | -1.854E-06 | 8.1643E-09 |
| 11 | -2.6144 | 4.8123E-03 | -5.0252E-04 | -3.094E-05 | 1.3058E-05 | -7.9535E-07 |
| 12 | 10.847 | 1.9685E-04 | 7.928E-05 | -1.9477E-05 | 3.6749E-06 | -1.8109E-07 |
| 13 | 7.9257 | 2.9031E-04 | 2.878E-05 | -9.5636E-07 | 4.1903E-07 | -1.0113E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 19.49 | mm | 0.078 | printed | TABLE-US-00032 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 39.61 | mm | 0.317 | printed | TABLE-US-00032 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -85.13 | mm | 0.681 | printed | TABLE-US-00032 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -21.56 | mm | 0.172 | printed | TABLE-US-00032 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.14 | mm | 0.0571 | printed | TABLE-US-00032 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -8.9 | mm | 0.0712 | printed | TABLE-US-00032 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 33.83 | mm | 0.271 | printed | TABLE-US-00032 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
