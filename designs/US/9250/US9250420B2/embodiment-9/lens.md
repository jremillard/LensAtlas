# Miniature camera lens, 5 elements, 2.4 mm, f/2.15

- lens: US9250420B2/embodiment-9
- source: US9250420B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.4
- f_number: 2.15
- half_field_deg: 43.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing
system, image capturing device and mobile terminal". It has 5 elements and 10 aspheric surfaces. The
focal length is 2.4 mm at f/2.15, with a half field of 43.4 degrees.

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
- Half field: 43.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.082 | air | stop |
| 2 | 1.489 | 0.277 | 1.566 / 61.1 | element 1, asphere |
| 3 | 1.84 | 0.161 | air | asphere |
| 4 | 2.587 | 0.329 | 1.544 / 55.9 | element 2, asphere |
| 5 | -2.922 | 0.03 | air | asphere |
| 6 | 4.336 | 0.2 | 1.64 / 23.3 | element 3, asphere |
| 7 | 1.75 | 0.347 | air | asphere |
| 8 | -1.628 | 0.587 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.862 | 0.03 | air | asphere |
| 10 | 1.24 | 0.467 | 1.583 / 30.2 | element 5, asphere |
| 11 | 0.671 | 0.6 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.263 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.5921 | -1.0531E-01 | 4.2554E-01 | -3.2095E+00 | 8.9735E+00 | -1.5118E+01 | 8.6661E+00 | -3.4461E-11 |
| 3 | -5.6478 | -1.2684E-01 | -5.1754E-01 | -4.5411E-01 | 4.5484E-01 | -3.6175E+00 | 4.9796E+00 | 3.2121E-12 |
| 4 | -31.193 | 5.2595E-02 | -1.6362E+00 | 4.9378E+00 | -2.2197E+01 | 4.2858E+01 | -2.5842E+01 | 1.8225E-12 |
| 5 | -62.488 | -6.8047E-01 | 2.4493E+00 | -1.0461E+01 | 2.3917E+01 | -2.4278E+01 | 8.6819E+00 | 3.7203E-11 |
| 6 | -23.69 | -5.609E-01 | 3.0073E+00 | -1.4208E+01 | 4.3931E+01 | -7.4358E+01 | 6.325E+01 | -2.1666E+01 |
| 7 | -9.7048 | -1.9692E-02 | 3.0005E-01 | -1.2233E+00 | 3.0949E+00 | -4.1415E+00 | 2.5901E+00 | -5.9421E-01 |
| 8 | -4.4986 | 1.824E-01 | -7.7511E-01 | 2.0632E+00 | -3.0527E+00 | 3.4451E+00 | -2.4216E+00 | 6.9321E-01 |
| 9 | -2.8803 | -2.7685E-01 | 2.8575E-01 | 2.1056E-01 | -1.2038E+00 | 1.9922E+00 | -1.3264E+00 | 3.0698E-01 |
| 10 | -5.5842 | -3.8801E-01 | 4.4299E-01 | -3.5282E-01 | 1.9389E-01 | -6.6636E-02 | 1.2734E-02 | -1.0381E-03 |
| 11 | -3.6819 | -2.449E-01 | 2.223E-01 | -1.4113E-01 | 5.7006E-02 | -1.4116E-02 | 1.967E-03 | -1.195E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.4 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 10.73 | mm | 0.0858 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.58 | mm | 0.0206 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.73 | mm | 0.0378 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.65 | mm | 0.0212 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.59 | mm | 0.0287 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
