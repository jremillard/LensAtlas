# Miniature camera lens, 5 elements, 2.8 mm, f/2.48

- lens: US8780459B2/embodiment-2
- source: US8780459B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.8
- f_number: 2.48
- half_field_deg: 44.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Optical imaging lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 2.8 mm at f/2.48, with a half field
of 44.9 degrees.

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
- Half field: 44.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.742 | 0.384 | 1.544 / 55.9 | element 1, asphere |
| 2 | -6 | -0.034 | air | asphere |
| 3 | infinity | 0.131 | air | stop |
| 4 | -2.015 | 0.289 | 1.64 / 23.3 | element 2, asphere |
| 5 | -1.951 | 0.351 | air | asphere |
| 6 | -1.352 | 0.26 | 1.64 / 23.3 | element 3, asphere |
| 7 | -100 | 0.056 | air | asphere |
| 8 | -15.658 | 1.012 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.624 | 0.183 | air | asphere |
| 10 | -100 | 0.419 | 1.53 / 55.8 | element 5, asphere |
| 11 | 0.767 | 0.7 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.237 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -11.177 | 1.7638E-01 | -3.4076E-01 | -1.4516E-01 | -3.4946E-01 | -1.4404E-01 | 8.3173E-02 |
| 2 | -47.81 | -9.2084E-02 | -3.5462E-01 | 8.6057E-02 | 1.7139E-01 | -3.636E-01 | 1.53E-01 |
| 4 | -13.505 | 1.9458E-02 | -1.6468E-01 | 6.1606E-01 | -4.5623E-01 | 1.3753E+00 | -6.9235E-01 |
| 5 | -3.6274 | 7.5413E-02 | -1.7745E-02 | -4.6645E-01 | 9.2963E-01 | 3.9895E-01 | -5.6945E-02 |
| 6 | -2.0912 | -4.1035E-01 | -6.3283E-01 | 4.0667E-01 | 9.5642E-01 | 2.9805E-01 | 0 |
| 7 | -50 | -1.7344E-01 | -1.1176E-01 | 1.7497E-01 | -1.4077E-02 | -7.9616E-04 | 0 |
| 8 | 10 | -4.2851E-02 | 1.0352E-01 | -2.3598E-01 | 2.9169E-01 | -1.6633E-01 | 3.5321E-02 |
| 9 | -2.9275 | -2.8056E-01 | 2.1684E-01 | -1.2581E-01 | 7.5346E-02 | -1.5375E-02 | -7.1942E-04 |
| 10 | -50 | -3.1302E-02 | -2.6367E-02 | 1.2215E-02 | -9.1331E-04 | -1.5748E-04 | 1.8641E-05 |
| 11 | -6.5971 | -5.8489E-02 | 1.4345E-02 | -5.3865E-03 | 1.5578E-03 | -2.5328E-04 | 1.6549E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.8 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.53 | mm | 0.0202 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 34.77 | mm | 0.278 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.14 | mm | 0.0171 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.17 | mm | 0.00936 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.43 | mm | 0.0114 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
