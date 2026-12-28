# Wide-angle lens, 6 elements, 1.38 mm, f/2.05

- lens: US10215962B2/embodiment-6
- source: US10215962B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.38
- f_number: 2.05
- half_field_deg: 94.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN Precision Co., Ltd. from the patent "Optical imaging lens system, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 1.38 mm at f/2.05, with a half field of 94.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 94.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.622 | 0.8 | 1.545 / 56.1 | element 1, asphere |
| 2 | 0.821 | 2.361 | air | asphere |
| 3 | -22.932 | 0.781 | 1.66 / 20.4 | element 2, asphere |
| 4 | -4.861 | 0.243 | air | asphere |
| 5 | -3.21 | 1.5 | 1.639 / 23.3 | element 3, asphere |
| 6 | -2.257 | -0.163 | air | asphere |
| 7 | infinity | 0.447 | air | stop |
| 8 | 4.142 | 1.488 | 1.544 / 56 | element 4, asphere |
| 9 | -1.351 | 0.035 | air | asphere |
| 10 | -1.105 | 0.62 | 1.66 / 20.4 | element 5, asphere |
| 11 | -19.275 | 0.162 | air | asphere |
| 12 | infinity | 0.05 | air |  |
| 13 | 2.417 | 2.26 | 1.544 / 56 | element 6, asphere |
| 14 | -5.149 | 0.7 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.586 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -6.0218 | -4.7146E-03 | 3.3907E-04 | -9.5116E-06 | 1.0422E-07 | 0 | 0 | 0 |
| 2 | -1.3888 | 9.4065E-02 | 1.4723E-02 | -5.136E-03 | 0 | 0 | 0 | 0 |
| 3 | 90 | -1.2658E-02 | -8.5867E-03 | -7.3992E-03 | 7.6975E-03 | -1.5071E-03 | -5.2374E-06 | 0 |
| 4 | 4.1159 | 3.5273E-02 | -4.5543E-02 | 5.8093E-02 | -3.8095E-02 | 1.4756E-02 | -7.1921E-04 | 0 |
| 5 | -26.249 | -6.1309E-02 | 6.0739E-02 | -5.7888E-02 | 3.5967E-02 | -9.13E-03 | 0 | 0 |
| 6 | -7.75 | -1.0083E-01 | 6.6917E-02 | -6.4351E-02 | 4.421E-02 | -1.3259E-02 | 0 | 0 |
| 8 | -89.99 | 9.4583E-02 | -2.0696E-01 | 2.3722E-01 | -1.5991E-01 | 4.0983E-02 | 0 | 0 |
| 9 | -0.54727 | -1.5526E-01 | 3.0213E-01 | -2.0231E-01 | 4.9009E-02 | 1.26E-03 | -1.3563E-03 | 0 |
| 10 | -1.5601 | 2.9839E-02 | -3.8186E-02 | 1.3439E-01 | -1.6254E-01 | 7.7681E-02 | -1.2843E-02 | 0 |
| 11 | -56.629 | 1.5485E-01 | -1.6714E-01 | 1.1885E-01 | -5.6332E-02 | 1.6454E-02 | -2.6557E-03 | 1.8197E-04 |
| 13 | -3.2369 | -1.579E-02 | 6.7045E-03 | -2.8854E-04 | -3.8047E-04 | 1.1693E-04 | -1.4784E-05 | 7.109E-07 |
| 14 | -1.691 | -5.7977E-02 | 3.4316E-02 | -1.202E-02 | 2.9838E-03 | -4.2298E-04 | 2.7743E-05 | -5.4969E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.38 | mm | 0.006 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.6 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 9.19 | mm | 0.0735 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.38 | mm | 0.059 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.07 | mm | 0.0166 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.8 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 3.38 | mm | 0.027 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
