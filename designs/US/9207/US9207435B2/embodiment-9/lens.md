# Miniature camera lens, 5 elements, 3.59 mm, f/2.2

- lens: US9207435B2/embodiment-9
- source: US9207435B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.59
- f_number: 2.2
- half_field_deg: 38.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens system,
imaging device and mobile terminal". It has 5 elements and 10 aspheric surfaces. The focal length is
3.59 mm at f/2.2, with a half field of 38.1 degrees.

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
- Half field: 38.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.283 | air | stop |
| 2 | 1.309 | 0.499 | 1.543 / 56.5 | element 1, asphere |
| 3 | 13.624 | 0.057 | air | asphere |
| 4 | 11.877 | 0.2 | 1.639 / 23.5 | element 2, asphere |
| 5 | 2.458 | 0.439 | air | asphere |
| 6 | 17.666 | 0.321 | 1.543 / 56.5 | element 3, asphere |
| 7 | 66.553 | 0.463 | air | asphere |
| 8 | 9.22 | 0.482 | 1.543 / 56.5 | element 4, asphere |
| 9 | 31.023 | 0.13 | air | asphere |
| 10 | 1.829 | 0.78 | 1.535 / 55.7 | element 5, asphere |
| 11 | 1.159 | 0.4 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.266 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.10326 | -1.2596E-02 | 1.3045E-01 | -4.0347E-01 | 5.7896E-01 | -2.4633E-01 | -1.1079E-01 | 0 |
| 3 | -1 | -3.8565E-02 | -1.6302E-01 | 1.1726E+00 | -2.4398E+00 | 2.0984E+00 | -7.6606E-01 | 0 |
| 4 | -29.871 | -1.0704E-01 | 1.2686E-01 | 7.3452E-01 | -2.0235E+00 | 1.743E+00 | -4.7771E-01 | 0 |
| 5 | -5.7016 | 1.8888E-02 | 2.2849E-01 | 2.4296E-03 | -3.1513E-02 | -4.4074E-01 | 7.1968E-01 | 0 |
| 6 | -29.475 | -1.7826E-01 | -1.7585E-01 | -1.899E-01 | 3.2006E+00 | -8.8834E+00 | 1.0135E+01 | -4.1666E+00 |
| 7 | -1 | -1.5665E-01 | -3.1134E-02 | -8.1771E-01 | 2.9803E+00 | -4.5556E+00 | 3.3077E+00 | -9.0858E-01 |
| 8 | -1 | 3.1818E-01 | -6.855E-01 | 7.7158E-01 | -5.9404E-01 | 2.6623E-01 | -6.0931E-02 | 5.5365E-03 |
| 9 | -1 | 1.555E-01 | -1.8486E-01 | 1.1344E-01 | -5.9042E-02 | 2.1119E-02 | -4.1353E-03 | 3.3115E-04 |
| 10 | -1.1533 | -4.001E-01 | 2.5334E-01 | -1.0087E-01 | 2.6127E-02 | -4.1752E-03 | 3.7449E-04 | -1.4544E-05 |
| 11 | -4.4655 | -1.6513E-01 | 1.0858E-01 | -5.4899E-02 | 1.7648E-02 | -3.3489E-03 | 3.4147E-04 | -1.4322E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.59 | mm | 0.0144 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.63 | mm | 0.021 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.89 | mm | 0.0391 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 44.16 | mm | 0.353 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 23.95 | mm | 0.192 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -9.97 | mm | 0.0798 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
