# Miniature camera lens, 3 elements, 2.229 mm, f/2.47

- lens: US11366292B2/embodiment-2
- source: US11366292B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.229
- f_number: 2.47
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 3 elements and 6 aspheric surfaces. The focal length is 2.229 mm at f/2.47, with a half field of
38.5 degrees.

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
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.402 | air | stop in the patent, stop |
| 2 | 2.008 | 0.471 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | -1.535 | 0.314 | air | 2 in the patent, asphere |
| 4 | -0.935 | 0.295 | 1.661 / 20.53 | 3 in the patent, element 2, asphere |
| 5 | -3.271 | 0.266 | air | 4 in the patent, asphere |
| 6 | 0.924 | 0.788 | 1.5346 / 55.69 | 5 in the patent, element 3, asphere |
| 7 | 1.19 | 0.4 | air | 6 in the patent, asphere |
| 8 | infinity | 0.21 | 1.5168 / 64.17 | 7 in the patent |
| 9 | infinity | 0.265 | air | 8 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -92.514 | 8.6913E-01 | -8.1391E+00 | 9.2899E+00 | 4.4691E+02 | -5.6111E+03 | 3.4004E+04 | -1.168E+05 |
| 3 | -32.785 | -1.7321E+00 | 8.6046E+00 | -6.8684E+01 | 2.9133E+02 | 1.4748E+03 | -2.8E+04 | 1.6037E+05 |
| 4 | -7.1749 | -2.169E+00 | 1.7789E+01 | -1.1798E+02 | 6.4519E+02 | -2.0466E+03 | 2.5748E+03 | 2.9456E+03 |
| 5 | -43.541 | -2.1934E+00 | 1.7965E+01 | -1.3227E+02 | 8.1523E+02 | -3.427E+03 | 9.3251E+03 | -1.5542E+04 |
| 6 | -16.69 | 3.589E-01 | -5.3134E+00 | 2.3261E+01 | -6.2162E+01 | 1.0681E+02 | -1.1661E+02 | 7.6978E+01 |
| 7 | -9.711 | 1.2016E-01 | -9.4931E-01 | 1.877E+00 | -2.1193E+00 | 1.4442E+00 | -5.9068E-01 | 1.3745E-01 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 2.1671E+05 | -1.6942E+05 |
| 3 | -4.2961E+05 | 4.5317E+05 |
| 4 | -1.2161E+04 | 1.004E+04 |
| 5 | 1.4208E+04 | -5.3406E+03 |
| 6 | -2.7672E+01 | 4.1302E+00 |
| 7 | -1.6227E-02 | 7.452E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.229 | mm | 0.00892 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.5 deg | 1.814 | mm | 0.0363 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
