# Miniature camera lens, 5 elements, 4.6 mm, f/2.25

- lens: US9411133B1/embodiment-9
- source: US9411133B1
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.6
- f_number: 2.25
- half_field_deg: 26.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing device and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 4.6 mm at f/2.25, with a half field of 26.1 degrees.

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
- Half field: 26.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.36 | air | stop |
| 2 | 1.494 | 0.646 | 1.544 / 55.9 | element 1, asphere |
| 3 | 82.713 | 0.055 | air | asphere |
| 4 | 2.938 | 0.288 | 1.639 / 23.5 | element 2, asphere |
| 5 | 1.359 | 0.882 | air | asphere |
| 6 | 100 | 0.307 | 1.544 / 55.9 | element 3, asphere |
| 7 | -5.016 | 0.17 | air | asphere |
| 8 | -1.114 | 0.3 | 1.639 / 23.5 | element 4, asphere |
| 9 | -1.262 | 0.288 | air | asphere |
| 10 | 1.963 | 0.49 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.388 | 0.7 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.548 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.093626 | 7.8555E-04 | 2.0832E-02 | -3.4772E-02 | -2.6585E-02 | 8.471E-02 | -5.134E-02 | 0 |
| 3 | 20 | -8.3642E-02 | 1.3573E-01 | -8.6292E-02 | -1.9624E-02 | 4.1441E-02 | -2.0803E-02 | 0 |
| 4 | -21.714 | -1.1013E-01 | 1.3978E-01 | 2.5141E-02 | -1.602E-01 | 1.0144E-01 | -1.1777E-02 | 0 |
| 5 | -3.6218 | 2.8869E-02 | 6.4898E-02 | 1.4436E-01 | -2.2024E-01 | 1.1647E-01 | 3.5447E-02 | 0 |
| 6 | 1 | -8.1038E-02 | -7.984E-02 | -2.3333E-01 | 6.9395E-01 | -8.7228E-01 | 5.0337E-01 | -1.1288E-01 |
| 7 | 10.098 | 3.6441E-02 | -1.1569E-01 | 4.6691E-02 | -1.6742E-02 | 1.2441E-03 | 2.4424E-03 | 0 |
| 8 | -7.3671 | -2.3904E-01 | 7.7734E-01 | -1.2095E+00 | 1.1413E+00 | -6.1794E-01 | 1.7823E-01 | -2.1565E-02 |
| 9 | -0.7233 | 4.4522E-02 | 2.196E-01 | -3.4449E-01 | 2.8848E-01 | -1.1085E-01 | 1.6437E-02 | -3.8674E-04 |
| 10 | -21.12 | -1.7965E-01 | 1.0024E-01 | -5.473E-02 | 2.663E-02 | -7.3097E-03 | 9.7659E-04 | -4.9765E-05 |
| 11 | -8.2277 | -1.307E-01 | 6.6308E-02 | -3.1237E-02 | 1.0794E-02 | -2.4103E-03 | 3.0722E-04 | -1.607E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.6 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.79 | mm | 0.0223 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.26 | mm | 0.0341 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.79 | mm | 0.0703 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -70.51 | mm | 0.564 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -12.44 | mm | 0.0995 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
