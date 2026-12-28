# Infrared lens, 5 elements, 1.88 mm, f/1.75

- lens: US10073247B2/table-21
- source: US10073247B2
- example: Table 21, TABLE-US-00021 in text.md
- type: infrared lens
- elements: 5
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 1.88
- f_number: 1.75
- half_field_deg: 75
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly, image capturing device and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 1.88 mm at f/1.75, with a half field of 75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 75.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -664.758 | 1 | 1.626 / 21.5 | element 1, asphere |
| 2 | 3.249 | 0.764 | air | asphere |
| 3 | -5.923 | 0.8 | 1.616 / 23.5 | element 2, asphere |
| 4 | 6.105 | 1.266 | air | asphere |
| 5 | 11.129 | 1.362 | 1.616 / 23.5 | element 3, asphere |
| 6 | -3.5 | -0.122 | air | asphere |
| 7 | infinity | 0.222 | air | stop |
| 8 | 1.911 | 1.514 | 1.505 / 56.8 | element 4, asphere |
| 9 | 193.947 | 1.394 | air | asphere |
| 10 | -3.551 | 0.8 | 1.616 / 23.5 | element 5, asphere |
| 11 | -5.5 | 0.5 | air | asphere |
| 12 | infinity | 0.4 | 1.508 / 64.2 |  |
| 13 | infinity | 0.096 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1 | -1.3451E-02 | 5.1078E-03 | -7.5513E-04 | 5.3419E-05 | -1.4898E-06 | 4.9051E-21 | 7.0342E-23 |
| 2 | 3.1321 | -2.5969E-02 | 1.7369E-02 | -6.8633E-03 | 4.0129E-03 | -5.5834E-04 | 4.9017E-21 | 7.0312E-23 |
| 3 | -1 | 3.9068E-02 | -8.4614E-03 | 3.0231E-03 | -1.2891E-03 | 3.8019E-19 | 0 | 0 |
| 4 | 18.176 | 6.415E-02 | -1.0235E-02 | -6.753E-03 | -1.6801E-03 | 3.7999E-19 | 0 | 0 |
| 5 | -1 | 8.5395E-03 | -1.0337E-02 | 2.7429E-03 | -2.9965E-03 | 7.7758E-20 | 0 | 0 |
| 6 | 0.8746 | -6.3512E-03 | -2.9836E-03 | -1.2667E-03 | -8.7844E-05 | 7.8658E-20 | 4.904E-21 | 7.0313E-23 |
| 8 | -0.10278 | 9.8389E-04 | 5.6487E-04 | 4.0982E-04 | -6.2285E-05 | 7.8321E-20 | 4.9011E-21 | 7.0312E-23 |
| 9 | -1 | 5.4986E-02 | 1.7533E-02 | -3.5802E-03 | 4.0619E-03 | 7.8065E-20 | 0 | 0 |
| 10 | 0.37054 | -4.6831E-02 | 1.2161E-03 | -7.0745E-03 | 1.4577E-03 | 7.9167E-10 | 0 | 0 |
| 11 | -1 | -8.072E-02 | 1.4443E-02 | -2.6778E-03 | 9.8629E-05 | 6.3261E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.88 | mm | 0.00752 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.16 | mm | 0.0413 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.76 | mm | 0.0381 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.48 | mm | 0.0358 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.81 | mm | 0.0305 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -19.28 | mm | 0.154 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
