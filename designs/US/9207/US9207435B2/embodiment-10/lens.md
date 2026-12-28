# Miniature camera lens, 5 elements, 3.63 mm, f/2.25

- lens: US9207435B2/embodiment-10
- source: US9207435B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.63
- f_number: 2.25
- half_field_deg: 37.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens system,
imaging device and mobile terminal". It has 5 elements and 10 aspheric surfaces. The focal length is
3.63 mm at f/2.25, with a half field of 37.7 degrees.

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
- Half field: 37.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.278 | air | stop |
| 2 | 1.314 | 0.514 | 1.544 / 55.9 | element 1, asphere |
| 3 | 25.705 | 0.048 | air | asphere |
| 4 | 15.628 | 0.2 | 1.639 / 23.5 | element 2, asphere |
| 5 | 2.48 | 0.446 | air | asphere |
| 6 | 13.499 | 0.314 | 1.53 / 55.8 | element 3, asphere |
| 7 | 31.104 | 0.448 | air | asphere |
| 8 | 6.252 | 0.405 | 1.53 / 55.8 | element 4, asphere |
| 9 | 4.268 | 0.122 | air | asphere |
| 10 | 1.865 | 0.956 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.391 | 0.4 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.205 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.11642 | -1.4044E-02 | 1.2828E-01 | -4.0184E-01 | 5.6647E-01 | -2.4428E-01 | -1.0845E-01 | 0 |
| 3 | -1 | -3.5337E-02 | -1.4801E-01 | 1.1241E+00 | -2.3674E+00 | 1.9963E+00 | -6.6675E-01 | 0 |
| 4 | -29.797 | -1.0558E-01 | 1.1951E-01 | 7.7335E-01 | -2.0966E+00 | 1.785E+00 | -4.1662E-01 | 0 |
| 5 | -6.2612 | 1.4503E-02 | 2.3218E-01 | -2.6046E-02 | -5.7589E-02 | -2.7838E-01 | 6.0278E-01 | 0 |
| 6 | -18.431 | -1.7472E-01 | -1.7634E-01 | -1.8589E-01 | 3.1979E+00 | -8.8977E+00 | 1.0139E+01 | -4.1666E+00 |
| 7 | -1 | -1.5774E-01 | -2.3956E-02 | -8.2036E-01 | 2.9812E+00 | -4.5519E+00 | 3.3065E+00 | -9.0885E-01 |
| 8 | -1 | 2.9947E-01 | -6.9723E-01 | 7.718E-01 | -5.9257E-01 | 2.6603E-01 | -6.0995E-02 | 5.591E-03 |
| 9 | -1 | 8.6214E-02 | -1.6948E-01 | 1.1392E-01 | -5.9197E-02 | 2.1072E-02 | -4.1404E-03 | 3.3067E-04 |
| 10 | -0.89508 | -3.9527E-01 | 2.5256E-01 | -1.0098E-01 | 2.6127E-02 | -4.1766E-03 | 3.7493E-04 | -1.4541E-05 |
| 11 | -4.1394 | -1.6898E-01 | 1.099E-01 | -5.4908E-02 | 1.762E-02 | -3.3524E-03 | 3.4178E-04 | -1.4256E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.63 | mm | 0.0145 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.53 | mm | 0.0202 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.64 | mm | 0.0371 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 44.73 | mm | 0.358 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -27.3 | mm | 0.218 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -34.81 | mm | 0.278 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
