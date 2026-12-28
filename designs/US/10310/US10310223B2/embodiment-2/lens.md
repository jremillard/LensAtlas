# Miniature camera lens, 6 elements, 8.61 mm, f/2.06

- lens: US10310223B2/embodiment-2
- source: US10310223B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.61
- f_number: 2.06
- half_field_deg: 18
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing device and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 8.61 mm at f/2.06, with a half field of 18 degrees.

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
- Half field: 18.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.74 | air | stop |
| 2 | 3.262 | 2.072 | 1.544 / 55.9 | element 1, asphere |
| 3 | -37.805 | 0.221 | air | asphere |
| 4 | -7.027 | 0.643 | 1.583 / 30.2 | element 2, asphere |
| 5 | -3.826 | 0.1 | air | asphere |
| 6 | 122.57 | 1.184 | 1.66 / 20.4 | element 3, asphere |
| 7 | 2.273 | 0.736 | air | asphere |
| 8 | -71.824 | 1.181 | 1.639 / 23.3 | element 4, asphere |
| 9 | -8.178 | 0.334 | air | asphere |
| 10 | 6.632 | 0.927 | 1.544 / 55.9 | element 5, asphere |
| 11 | 15.095 | 1.384 | air | asphere |
| 12 | -5.816 | 0.35 | 1.515 / 56.5 | element 6, asphere |
| 13 | -46.555 | 0.3 | air | asphere |
| 14 | infinity | 0.25 | 1.517 / 64.2 |  |
| 15 | infinity | 0.24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.031257 | -2.8001E-05 | -6.5218E-05 | 2.2454E-05 | -6.8038E-06 | 3.8956E-07 | 0 | 0 |
| 3 | 90 | -3.5479E-03 | 2.9064E-03 | -1.3773E-03 | 3.1348E-04 | -2.4286E-05 | 0 | 0 |
| 4 | -60.07 | -1.444E-02 | 1.837E-02 | -9.0414E-03 | 2.4589E-03 | -3.3823E-04 | 1.8876E-05 | 0 |
| 5 | -20.175 | 2.7965E-02 | -5.5236E-03 | 2.152E-03 | -1.2847E-03 | 3.5839E-04 | -3.8723E-05 | 0 |
| 6 | -90 | 2.8689E-02 | -2.2599E-02 | 1.0025E-02 | -3.4614E-03 | 6.5223E-04 | -5.4078E-05 | 0 |
| 7 | -1.1379 | -2.6713E-02 | 1.2987E-02 | -4.0285E-03 | 7.4954E-04 | -5.1977E-05 | 0 | 0 |
| 8 | -90 | -7.532E-03 | 3.5141E-03 | -4.2878E-04 | 1.8116E-05 | 1.35E-05 | 0 | 0 |
| 9 | -90 | -5.2412E-02 | 3.3245E-02 | -1.5927E-02 | 4.6479E-03 | -7.9699E-04 | 7.1594E-05 | -2.3265E-06 |
| 10 | -27.743 | -3.7551E-02 | 2.868E-02 | -1.1324E-02 | 2.1909E-03 | -2.3979E-04 | 1.3569E-05 | -2.4975E-07 |
| 11 | -90 | -2.0008E-02 | 1.3945E-02 | -2.5014E-03 | -2.8245E-04 | 1.4128E-04 | -1.6771E-05 | 6.7391E-07 |
| 12 | 2.7534 | -5.3672E-02 | 3.1409E-02 | -7.0359E-03 | 9.3463E-04 | -7.2032E-05 | 2.9306E-06 | -4.2257E-08 |
| 13 | -90 | -4.7078E-02 | 1.7479E-02 | -3.3427E-03 | 3.9573E-04 | -3.0902E-05 | 2.149E-06 | -9.2542E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.61 | mm | 0.0344 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.62 | mm | 0.045 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 13.41 | mm | 0.107 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.52 | mm | 0.0282 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 14.34 | mm | 0.115 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 20.95 | mm | 0.168 | printed | TABLE-US-00004 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -12.95 | mm | 0.104 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
