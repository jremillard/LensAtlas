# Miniature camera lens, 5 elements, 2.37 mm, f/2.38

- lens: US9128266B2/embodiment-8
- source: US9128266B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.37
- f_number: 2.38
- half_field_deg: 42.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly, image capturing device and mobile terminal". It has 5 elements and 10 aspheric surfaces.
The focal length is 2.37 mm at f/2.38, with a half field of 42.9 degrees.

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
- Half field: 42.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.383 | 0.266 | 1.544 / 55.9 | element 1, asphere |
| 2 | -9.587 | 0.005 | air | asphere |
| 3 | infinity | 0.098 | air | stop |
| 4 | 14.954 | 0.339 | 1.544 / 55.9 | element 2, asphere |
| 5 | -6.685 | 0.248 | air | asphere |
| 6 | -2.91 | 0.2 | 1.639 / 23.5 | element 3, asphere |
| 7 | -5.724 | 0.133 | air | asphere |
| 8 | -1.633 | 0.647 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.235 | 0.168 | air | asphere |
| 10 | 0.807 | 0.466 | 1.535 / 55.7 | element 5, asphere |
| 11 | 0.68 | 0.8 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.232 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -20 | -2.7329E-02 | 3.6983E-01 | -3.3588E+00 | 1.635E+01 | -4.3217E+01 | 6.2157E+01 | -3.6719E+01 |
| 2 | -20 | -3.1093E-02 | 5.2314E-02 | 1.3722E+00 | -7.7021E+00 | 2.6027E+01 | -2.7983E+01 | -6.939E+00 |
| 4 | 50 | -1.1187E-01 | -7.0253E-02 | 7.6147E-01 | -7.654E+00 | 2.214E+01 | -2.6867E+01 | 1.4223E+01 |
| 5 | 16.192 | -4.7102E-01 | -3.6515E-01 | 7.4113E-01 | -5.1105E+00 | 1.218E+01 | -9.3783E+00 | 1.5105E+00 |
| 6 | 12.933 | -5.8833E-01 | -1.1431E+00 | 3.0586E+00 | -7.0121E+00 | 2.5151E+01 | -3.3297E+01 | 1.4665E+01 |
| 7 | -15.115 | -1.4365E-01 | 6.8941E-01 | -3.8592E+00 | 8.8097E+00 | -9.6441E+00 | 4.54E+00 | -3.3932E-01 |
| 8 | -3.7042 | 3.1477E-01 | 1.408E+00 | -6.7517E+00 | 1.2904E+01 | -1.365E+01 | 7.4571E+00 | -1.5265E+00 |
| 9 | 0.13121 | -2.636E-01 | 8.6391E-01 | -6.4193E-01 | 7.3572E-02 | 3.4653E-01 | -3.6413E-01 | 1.4748E-01 |
| 10 | -4.249 | -7.037E-02 | -1.6049E-01 | 3.365E-01 | -2.9795E-01 | 1.3192E-01 | -2.8639E-02 | 2.4388E-03 |
| 11 | -1.6125 | -4.2661E-01 | 3.9905E-01 | -2.4135E-01 | 9.1766E-02 | -2.1875E-02 | 2.9866E-03 | -1.762E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.37 | mm | 0.00948 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.63 | mm | 0.037 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 8.54 | mm | 0.0683 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -9.52 | mm | 0.0762 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.92 | mm | 0.0474 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 28.91 | mm | 0.231 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
