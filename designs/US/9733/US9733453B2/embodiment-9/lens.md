# Miniature camera lens, 6 elements, 4.56 mm, f/2.2

- lens: US9733453B2/embodiment-9
- source: US9733453B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.56
- f_number: 2.2
- half_field_deg: 40.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical system, image
capturing device, and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 4.56 mm at f/2.2, with a half field of 40.7 degrees.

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
- Half field: 40.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.27 | air | stop |
| 2 | 2.183 | 0.487 | 1.603 / 38 | element 1, asphere |
| 3 | -60.896 | 0.09 | air | asphere |
| 4 | 12.01 | 0.24 | 1.639 / 23.5 | element 2, asphere |
| 5 | 2.009 | 0.23 | air | asphere |
| 6 | 3.939 | 0.552 | 1.53 / 55.8 | element 3, asphere |
| 7 | -281.259 | 0.536 | air | asphere |
| 8 | -298.01 | 0.217 | 1.639 / 23.5 | element 4, asphere |
| 9 | 29.726 | 0.409 | air | asphere |
| 10 | -1.418 | 0.435 | 1.535 / 55.7 | element 5, asphere |
| 11 | -1.464 | 0.05 | air | asphere |
| 12 | 1.371 | 0.761 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.229 | 0.672 | air | asphere |
| 14 | infinity | 0.23 | 1.517 / 64.2 |  |
| 15 | infinity | 0.948 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.2088 | 5.4657E-03 | 4.3437E-03 | -4.4485E-03 | 4.101E-03 | 4.0524E-03 | -3.1892E-03 | 0 |
| 3 | -30 | 4.7005E-02 | -3.2727E-02 | 1.0472E-02 | 1.2961E-02 | -5.2942E-03 | -6.436E-03 | 0 |
| 4 | 3 | -4.2111E-02 | 3.0003E-02 | -1.8091E-02 | 3.6563E-03 | 5.0342E-03 | -8.8982E-03 | 0 |
| 5 | -7.7625 | 1.9048E-02 | 6.2526E-03 | 2.584E-03 | -4.0646E-04 | -4.8408E-03 | 2.6125E-03 | 0 |
| 6 | -14.06 | 1.2645E-02 | -1.4595E-02 | 5.0951E-03 | -5.6803E-03 | 1.3742E-03 | 0 | 0 |
| 7 | 3 | -1.9573E-02 | -5.3597E-03 | -4.7129E-03 | -2.6812E-03 | 9.6133E-04 | 0 | 0 |
| 8 | 3 | -1.4385E-01 | 1.0448E-02 | -4.1711E-03 | 2.1783E-03 | 2.3488E-03 | 1.1832E-03 | -7.393E-04 |
| 9 | -1 | -1.2339E-01 | -3.173E-03 | 1.0595E-02 | 1.0254E-03 | -2.8302E-04 | -1.8758E-05 | 0 |
| 10 | -12.63 | -7.2305E-02 | 5.4311E-03 | 1.2777E-02 | -2.1395E-03 | -7.646E-04 | -1.5578E-04 | 6.2416E-05 |
| 11 | -0.80436 | 5.9591E-03 | 4.9476E-03 | 3.4747E-03 | 2.1862E-04 | -1.6143E-04 | -4.3444E-05 | 7.0902E-06 |
| 12 | -7.6731 | -6.3E-02 | 1.5438E-02 | -4.9922E-03 | 1.3639E-03 | -2.0326E-04 | 1.5025E-05 | -4.3907E-07 |
| 13 | -4.3849 | -4.2085E-02 | 8.49E-03 | -1.5201E-03 | 1.8489E-04 | -1.4985E-05 | 6.9267E-07 | -1.2696E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.56 | mm | 0.0182 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.5 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.81 | mm | 0.0305 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.33 | mm | 0.0586 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -42.29 | mm | 0.338 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 36.73 | mm | 0.294 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 25.41 | mm | 0.203 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
