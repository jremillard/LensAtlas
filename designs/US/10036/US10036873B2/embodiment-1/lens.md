# Wide-angle lens, 6 elements, 2.63 mm, f/2.05

- lens: US10036873B2/embodiment-1
- source: US10036873B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.63
- f_number: 2.05
- half_field_deg: 46.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens, image
capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 2.63 mm at f/2.05, with a half field of 46.5 degrees.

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
- Half field: 46.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.152 | 0.307 | 1.544 / 55.9 | element 1, asphere |
| 2 | -3.058 | 0.03 | air | asphere |
| 3 | 0.894 | 0.303 | 1.515 / 56.5 | element 2, asphere |
| 4 | 0.88 | 0.211 | air | asphere |
| 5 | infinity | 0.106 | air | stop |
| 6 | 4.974 | 0.461 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.777 | 0.037 | air | asphere |
| 8 | 18.139 | 0.27 | 1.66 / 20.4 | element 4, asphere |
| 9 | 3.217 | 0.364 | air | asphere |
| 10 | -1.364 | 0.571 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.868 | 0.04 | air | asphere |
| 12 | 2.595 | 0.648 | 1.583 / 30.2 | element 6, asphere |
| 13 | 1.117 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.342 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -89.662 | 1.4246E-01 | -8.8256E-02 | 4.2965E-02 | -9.0866E-03 | 0 | 0 | 0 |
| 2 | -89.823 | 1.2046E-01 | -8.2974E-02 | 5.1685E-02 | -1.5541E-02 | 0 | 0 | 0 |
| 3 | -0.88233 | -1.0903E-01 | -1.5998E-01 | 1.9006E-01 | -3.5459E-01 | 0 | 0 | 0 |
| 4 | -4.0713 | 3.0249E-01 | -2.0578E-01 | -2.1017E-01 | 0 | 0 | 0 | 0 |
| 6 | -1 | 3.7337E-02 | -1.0296E-01 | 5.136E-01 | -9.1491E-01 | 0 | 0 | 0 |
| 7 | -1.8035 | -2.2054E-01 | 4.6318E-01 | -1.0507E+00 | 1.5375E+00 | -1.6445E+00 | 0 | 0 |
| 8 | 48.422 | -3.5601E-01 | 7.3229E-01 | -2.2445E+00 | 4.8187E+00 | -6.1384E+00 | 3.0734E+00 | 0 |
| 9 | -19.643 | -1.0952E-01 | 1.7947E-01 | -4.2365E-01 | 7.008E-01 | -6.2366E-01 | 2.2175E-01 | 0 |
| 10 | -0.79984 | 1.3474E-01 | -3.8368E-01 | 1.2711E+00 | -1.6754E+00 | 1.3413E+00 | -7.0416E-01 | 1.7225E-01 |
| 11 | -8.1567 | -1.0765E+00 | 2.6278E+00 | -4.4677E+00 | 5.0863E+00 | -3.3101E+00 | 1.1084E+00 | -1.4896E-01 |
| 12 | 0.68064 | -4.0322E-01 | 3.725E-01 | -2.5834E-01 | 1.1901E-01 | -3.3701E-02 | 5.2723E-03 | -3.5158E-04 |
| 13 | -5.5667 | -1.705E-01 | 1.0584E-01 | -4.7105E-02 | 1.2762E-02 | -1.9787E-03 | 1.5546E-04 | -4.5385E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.63 | mm | 0.0105 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 87.53 | mm | 0.7 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 17.16 | mm | 0.137 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.47 | mm | 0.0198 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.97 | mm | 0.0478 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.12 | mm | 0.025 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.01 | mm | 0.0321 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
