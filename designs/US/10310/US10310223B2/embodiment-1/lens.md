# Miniature camera lens, 6 elements, 8.84 mm, f/2.06

- lens: US10310223B2/embodiment-1
- source: US10310223B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.84
- f_number: 2.06
- half_field_deg: 17.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing device and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 8.84 mm at f/2.06, with a half field of 17.6 degrees.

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
- Half field: 17.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.77 | air | stop |
| 2 | 3.386 | 1.6 | 1.544 / 55.9 | element 1, asphere |
| 3 | -15.206 | 0.369 | air | asphere |
| 4 | -7.436 | 0.691 | 1.639 / 23.3 | element 2, asphere |
| 5 | -4.532 | 0.116 | air | asphere |
| 6 | 6.319 | 0.77 | 1.66 / 20.4 | element 3, asphere |
| 7 | 1.72 | 1.86 | air | asphere |
| 8 | -8.426 | 0.778 | 1.639 / 23.3 | element 4, asphere |
| 9 | -5.248 | 0.351 | air | asphere |
| 10 | -28.389 | 0.733 | 1.544 / 55.9 | element 5, asphere |
| 11 | -3.739 | 0.764 | air | asphere |
| 12 | -6.139 | 0.42 | 1.515 / 56.5 | element 6, asphere |
| 13 | 9.687 | 0.5 | air | asphere |
| 14 | infinity | 0.25 | 1.517 / 64.2 |  |
| 15 | infinity | 0.597 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.0086138 | 2.3021E-04 | -5.2824E-05 | 7.7831E-05 | -1.998E-05 | 1.6017E-06 | 0 | 0 |
| 3 | 41.097 | 2.8945E-03 | 3.2183E-03 | -1.3479E-03 | 2.4749E-04 | -1.5101E-05 | 0 | 0 |
| 4 | -59.947 | -1.4134E-02 | 1.8565E-02 | -9.135E-03 | 2.468E-03 | -3.2979E-04 | 1.6722E-05 | 0 |
| 5 | -27.957 | 2.4031E-02 | -5.5954E-03 | 2.697E-03 | -1.209E-03 | 3.8569E-04 | -4.452E-05 | 0 |
| 6 | -2.0074 | 2.6499E-02 | -2.2342E-02 | 1.0755E-02 | -3.2868E-03 | 6.1492E-04 | -5.1833E-05 | 0 |
| 7 | -1.1345 | -2.6953E-02 | 1.2891E-02 | -4.1413E-03 | 9.5536E-04 | -9.958E-05 | 0 | 0 |
| 8 | -7.6213 | -1.1887E-02 | 2.0663E-03 | -1.9106E-04 | 2.54E-05 | -2.4212E-06 | 0 | 0 |
| 9 | -43.868 | -5.9339E-02 | 3.3881E-02 | -1.6041E-02 | 4.656E-03 | -7.9052E-04 | 7.1981E-05 | -2.6867E-06 |
| 10 | -86.898 | -3.941E-02 | 2.7684E-02 | -1.1345E-02 | 2.2039E-03 | -2.3623E-04 | 1.3807E-05 | -3.6334E-07 |
| 11 | 0.78643 | -1.1801E-02 | 1.4268E-02 | -2.5604E-03 | -2.8577E-04 | 1.4197E-04 | -1.6492E-05 | 6.5982E-07 |
| 12 | 1.9169 | -4.521E-02 | 3.0565E-02 | -7.1295E-03 | 9.3689E-04 | -7.1385E-05 | 2.9405E-06 | -4.9555E-08 |
| 13 | 8.789 | -5.6202E-02 | 1.8784E-02 | -3.4194E-03 | 4.0686E-04 | -3.4449E-05 | 2.0294E-06 | -6.0823E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.84 | mm | 0.0354 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.25 | mm | 0.042 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 16.62 | mm | 0.133 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.84 | mm | 0.0307 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 19.89 | mm | 0.159 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 7.84 | mm | 0.0627 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -7.24 | mm | 0.0579 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
