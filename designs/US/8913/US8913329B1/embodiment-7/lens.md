# Miniature camera lens, 5 elements, 2.91 mm, f/2.2

- lens: US8913329B1/embodiment-7
- source: US8913329B1
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.91
- f_number: 2.2
- half_field_deg: 37.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image lens assembly". It has
5 elements and 10 aspheric surfaces. The focal length is 2.91 mm at f/2.2, with a half field of 37.3
degrees.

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
- Half field: 37.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.326 | 0.45 | 1.544 / 55.9 | element 1, asphere |
| 2 | 22.263 | 0.019 | air | asphere |
| 3 | infinity | 0.129 | air | stop |
| 4 | -2.951 | 0.153 | 1.65 / 21.4 | element 2, asphere |
| 5 | -5.396 | 0.194 | air | asphere |
| 6 | -51.35 | 0.277 | 1.65 / 21.4 | element 3, asphere |
| 7 | 4.445 | 0.256 | air | asphere |
| 8 | -4.078 | 0.917 | 1.543 / 48.7 | element 4, asphere |
| 9 | -0.971 | 0.464 | air | asphere |
| 10 | 1.705 | 0.311 | 1.583 / 30.2 | element 5, asphere |
| 11 | 0.719 | 0.5 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -7.7642 | 4.2788E-01 | -5.2493E-01 | 7.3819E-01 | -5.4858E-01 | -1.3081E-01 | 1.5632E-01 | 0 |
| 2 | -30 | 3.7381E-02 | -3.6764E-02 | -4.8884E-01 | 1.6328E+00 | -2.4191E+00 | 1.4373E+00 | 0 |
| 4 | -18.699 | 8.8493E-02 | -1.9999E-01 | 8.0874E-01 | -1.8886E+00 | 4.5714E+00 | -3.2379E+00 | 0 |
| 5 | 20 | 3.5244E-02 | -1.9146E-01 | 1.7054E+00 | -5.7116E+00 | 1.1718E+01 | -8.2556E+00 | 0 |
| 6 | 20 | -5.3533E-01 | 1.4695E-01 | -5.2692E-02 | -2.1878E-01 | 3.8155E-02 | 0 | 0 |
| 7 | -22.635 | -2.411E-01 | 7.7675E-02 | 7.1874E-01 | -1.8569E+00 | 2.4129E+00 | -1.8697E+00 | 6.8272E-01 |
| 8 | -30 | -7.9401E-02 | -7.2761E-02 | 2.3815E-01 | 6.99E-03 | -2.5622E-01 | 1.2766E-01 | 0 |
| 9 | -3.2549 | -2.6525E-01 | 2.6796E-01 | -2.9255E-01 | 1.9822E-01 | -5.0224E-02 | 3.2298E-03 | 0 |
| 10 | -29.434 | -2.4492E-01 | 1.705E-01 | -6.2876E-02 | 1.3903E-02 | -1.6849E-03 | 8.4159E-05 | 0 |
| 11 | -5.0173 | -1.1456E-01 | 5.4021E-02 | -1.3648E-02 | 1.0234E-03 | 1.6175E-04 | -2.363E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.91 | mm | 0.0116 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.57 | mm | 0.0206 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.28 | mm | 0.0822 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.28 | mm | 0.0502 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.13 | mm | 0.017 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.41 | mm | 0.0193 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
