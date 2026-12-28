# Miniature camera lens, 7 elements, 5.5 mm, f/1.69

- lens: US11106011B2/embodiment-7
- source: US11106011B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.5
- f_number: 1.69
- half_field_deg: 24.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens system,
imaging apparatus and electronic device". It has 7 elements and 14 aspheric surfaces. The focal
length is 5.5 mm at f/1.69, with a half field of 24.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.964 | 0.964 | 1.53 / 55.8 | element 1, asphere |
| 2 | 34.869 | 0.119 | air | asphere |
| 3 | -5.243 | 0.238 | 1.66 / 20.4 | element 2, asphere |
| 4 | -4.697 | 0.248 | air | asphere |
| 5 | infinity | -0.125 | air | stop |
| 6 | -10.137 | 0.395 | 1.53 / 55.8 | element 3, asphere |
| 7 | -7.253 | 0.06 | air | asphere |
| 8 | 19.704 | 0.686 | 1.669 / 19.4 | element 4, asphere |
| 9 | 3.446 | 0.493 | air | asphere |
| 10 | 6.325 | 0.271 | 1.65 / 21.5 | element 5, asphere |
| 11 | 13.538 | 0.34 | air | asphere |
| 12 | -5.573 | 0.58 | 1.559 / 40.4 | element 6, asphere |
| 13 | 5.258 | 0.05 | air | asphere |
| 14 | 3.992 | 0.841 | 1.66 / 20.4 | element 7, asphere |
| 15 | 5.357 | 0.3 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.2 |  |
| 17 | infinity | 0.482 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.1766 | 1.3929E-02 | 1.1639E-03 | 5.4402E-04 | -2.5767E-04 | -4.3533E-05 | 0 | 0 |
| 2 | -89.928 | 7.6136E-02 | -5.5889E-02 | 2.0186E-02 | -3.3967E-03 | 2.0645E-04 | 0 | 0 |
| 3 | -3.1782 | 2.4629E-01 | -2.0291E-01 | 9.5981E-02 | -2.2192E-02 | 2.0807E-03 | 0 | 0 |
| 4 | 3.7454 | 3.2016E-01 | -2.0426E-01 | 3.6314E-02 | 2.8133E-02 | -1.0183E-02 | 0 | 0 |
| 6 | -80.777 | 1.7167E-01 | -4.4762E-02 | -8.3928E-02 | 7.5294E-02 | -1.5122E-02 | -1.1672E-03 | 0 |
| 7 | -37.071 | 5.8358E-02 | 3.2708E-03 | -5.5922E-02 | 4.1098E-02 | -9.328E-03 | 0 | 0 |
| 8 | 89.974 | 7.438E-03 | -6.61E-03 | -4.0936E-03 | -9.3649E-04 | 1.3524E-03 | 0 | 0 |
| 9 | -15.442 | 4.1938E-03 | 6.0056E-04 | -5.7399E-03 | -1.3324E-03 | 1.3793E-04 | 0 | 0 |
| 10 | 11.569 | -1.7591E-01 | 2.4407E-01 | -6.1906E-01 | 8.1003E-01 | -6.101E-01 | 2.2467E-01 | -2.9922E-02 |
| 11 | 89.82 | -1.9126E-01 | 2.5799E-01 | -5.8901E-01 | 7.5729E-01 | -5.4596E-01 | 2.0529E-01 | -3.0537E-02 |
| 12 | 13.098 | -9.3141E-02 | 8.0951E-02 | -1.8979E-01 | 2.2552E-01 | -1.1237E-01 | 2.0198E-02 | 0 |
| 13 | -86.99 | -2.3569E-01 | 2.8659E-01 | -2.4173E-01 | 1.1312E-01 | -2.7231E-02 | 2.5931E-03 | 0 |
| 14 | -54.316 | -2.228E-01 | 2.1367E-01 | -1.3855E-01 | 4.06E-02 | -9.2015E-04 | -1.9255E-03 | 2.8341E-04 |
| 15 | 4.3372 | -1.0383E-01 | 4.3672E-02 | -1.8423E-02 | 5.2921E-03 | -1.0376E-03 | 1.2937E-04 | -7.7096E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.5 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.89 | mm | 0.0311 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 58.25 | mm | 0.466 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 45.91 | mm | 0.367 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.35 | mm | 0.0508 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 17.98 | mm | 0.144 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.75 | mm | 0.038 | printed | TABLE-US-00018 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 19.06 | mm | 0.152 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
