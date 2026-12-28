# Wide-angle lens, 4 elements, 1.91 mm, f/2.1

- lens: US9904034B2/embodiment-2
- source: US9904034B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.91
- f_number: 2.1
- half_field_deg: 47.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens system, image
capturing apparatus and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 1.91 mm at f/2.1, with a half field of 47.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 400 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.147 | 0.288 | 1.544 / 56 | element 1, asphere |
| 2 | 2.65 | 0.1 | air | asphere |
| 3 | infinity | 0.111 | air | stop |
| 4 | -1.986 | 0.2 | 1.66 / 20.4 | element 2, asphere |
| 5 | -2.242 | 0.261 | air | asphere |
| 6 | -3.226 | 0.526 | 1.544 / 56 | element 3, asphere |
| 7 | -0.722 | 0.1 | air | asphere |
| 8 | 1.532 | 0.243 | 1.607 / 26.6 | element 4, asphere |
| 9 | 0.759 | 0.369 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 0.519 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.073181 | 8.4949E-02 | 5.46E-01 | -5.4919E-01 | 1.5337E+00 | 3.7983E+00 | 0 | 0 |
| 2 | -16.175 | 3.1858E-01 | -2.5493E-01 | 5.1973E+00 | -1.9824E+01 | 2.0017E+01 | 0 | 0 |
| 4 | 0.73545 | -1.796E-01 | -3.7075E-01 | -1.8684E+00 | 1.629E-01 | -1.5044E+01 | 0 | 0 |
| 5 | 3.7527 | 2.7845E-04 | 3.0845E-02 | -1.0466E+00 | 4.5747E-01 | -6.8798E+00 | 1.0175E+01 | 0 |
| 6 | 4.8684 | 3.2333E-02 | -6.6362E-02 | 3.3135E-01 | -9.2498E-02 | -2.9933E-01 | 1.5854E-01 | 0 |
| 7 | -1.3457 | 1.6983E-01 | -4.4846E-01 | 3.044E-01 | -2.1863E-02 | 4.6412E-01 | 2.5195E-02 | -3.2318E-01 |
| 8 | -26.658 | -3.5143E-02 | -1.6945E-01 | 2.0821E-01 | -1.4489E-01 | 6.0505E-02 | -1.1819E-02 | 6.2592E-04 |
| 9 | -6.3949 | -9.1797E-02 | 3.6336E-02 | -3.3242E-02 | 2.4893E-02 | -1.1868E-02 | 2.8423E-03 | -2.5541E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.91 | mm | 0.00764 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.48 | mm | 0.0278 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -38.29 | mm | 0.306 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.59 | mm | 0.0127 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.81 | mm | 0.0225 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
