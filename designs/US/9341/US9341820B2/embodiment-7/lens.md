# Camera lens, 5 elements, 10.29 mm, f/1.4

- lens: US9341820B2/embodiment-7
- source: US9341820B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.29
- f_number: 1.4
- half_field_deg: 12.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical system, image
capturing device and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 10.29 mm at f/1.4, with a half field of 12.5 degrees.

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
- Half field: 12.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.848 | 2.308 | 1.544 / 55.9 | element 1, asphere |
| 2 | -108.886 | 0.323 | air | asphere |
| 3 | infinity | 0.766 | air | stop |
| 4 | -3.968 | 0.7 | 1.639 / 23.5 | element 2, asphere |
| 5 | 37.421 | 0.407 | air | asphere |
| 6 | -39.068 | 1.248 | 1.639 / 23.5 | element 3, asphere |
| 7 | -3.501 | 0.05 | air | asphere |
| 8 | 4.258 | 1.328 | 1.639 / 23.5 | element 4, asphere |
| 9 | 1.597 | 0.239 | air | asphere |
| 10 | 2.211 | 2.069 | 1.544 / 55.9 | element 5, asphere |
| 11 | 9.024 | 0.6 | air | asphere |
| 12 | infinity | 5.5 | 1.517 / 64.2 |  |
| 13 | infinity | 0.651 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.10328 | 3.3169E-05 | 4.0545E-05 | -1.066E-05 | 7.7811E-07 | -3.3921E-08 | 0 | 0 |
| 2 | 20 | 2.7671E-03 | 3.1316E-05 | -3.7921E-05 | 2.2008E-06 | -4.2425E-08 | 0 | 0 |
| 4 | -6.4516 | 7.1187E-03 | -5.0689E-04 | -1.0253E-04 | 1.791E-05 | -1.0214E-06 | 2.0897E-08 | 0 |
| 5 | 18.282 | -6.9851E-03 | 2.9269E-03 | -6.2642E-04 | 6.7565E-05 | -3.5915E-06 | 7.55E-08 | 0 |
| 6 | 16.962 | -2.2437E-02 | 6.2069E-03 | -8.8897E-04 | 7.7464E-05 | -3.7908E-06 | 7.8457E-08 | 0 |
| 7 | -8.8989 | -4.1634E-03 | 1.0557E-03 | -1.494E-04 | 1.839E-05 | -1.5597E-06 | 6.8817E-08 | -1.1667E-09 |
| 8 | -0.7936 | 4.5553E-03 | -8.1211E-04 | -3.0907E-05 | 1.1467E-05 | -1.0112E-06 | 3.0767E-08 | 0 |
| 9 | -3.1213 | 3.0423E-03 | 4.5634E-03 | -1.6516E-03 | 2.3059E-04 | -1.2566E-05 | -1.7831E-07 | 3.1277E-08 |
| 10 | -3.8534 | 6.0916E-03 | 9.7002E-04 | -1.19E-04 | -1.0488E-04 | 2.9858E-05 | -3.0469E-06 | 1.1106E-07 |
| 11 | -90 | 1.3752E-02 | -5.6205E-03 | 1.7705E-03 | -3.9486E-04 | 5.5781E-05 | -4.3451E-06 | 1.4108E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.29 | mm | 0.0412 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 10.27 | mm | 0.0822 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.58 | mm | 0.0446 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.94 | mm | 0.0475 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.97 | mm | 0.0398 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.86 | mm | 0.0389 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
