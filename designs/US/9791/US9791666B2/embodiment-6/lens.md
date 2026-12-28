# Miniature camera lens, 4 elements, 3.76 mm, f/2.18

- lens: US9791666B2/embodiment-6
- source: US9791666B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.76
- f_number: 2.18
- half_field_deg: 18
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical system, image
capturing apparatus and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 3.76 mm at f/2.18, with a half field of 18 degrees.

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
- Half field: 18.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.9 | 0.886 | 1.544 / 55.9 | element 1, asphere |
| 2 | -2.573 | -0.131 | air | asphere |
| 3 | infinity | 0.181 | air | stop |
| 4 | -4.529 | 1.228 | 1.639 / 23.5 | element 2, asphere |
| 5 | 5.56 | 0.597 | air | asphere |
| 6 | -98.696 | 0.422 | 1.639 / 23.5 | element 3, asphere |
| 7 | -2.105 | 0.273 | air | asphere |
| 8 | -1.169 | 0.313 | 1.639 / 23.5 | element 4, asphere |
| 9 | -46.895 | 0.3 | air | asphere |
| 10 | infinity | 0.145 | 1.517 / 64.2 |  |
| 11 | infinity | 0.186 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -8.6344 | 1.181E-01 | -1.5522E-01 | 8.9876E-02 | -6.2031E-02 | 0 | 0 |
| 2 | -0.16664 | -4.918E-03 | -4.3174E-02 | 5.452E-03 | 0 | 0 | 0 |
| 4 | 7.3367 | 4.6047E-02 | -3.8049E-02 | 2.3806E-01 | -6.8427E-01 | 1.0061E+00 | -5.4647E-01 |
| 5 | -5.895 | 3.8684E-02 | -1.0388E-03 | -8.7572E-02 | 4.6237E-01 | -8.0735E-01 | 4.628E-01 |
| 6 | -1 | -3.8483E-02 | 6.3615E-02 | -9.0359E-01 | 1.183E+00 | -7.7481E-01 | 0 |
| 7 | 3.2467 | 2.4327E-01 | 3.3698E-01 | -2.4048E+00 | 4.0316E+00 | -3.25E+00 | 1.1449E+00 |
| 8 | -3.3326 | 4.1416E-01 | -8.3842E-01 | 3.2452E-01 | 5.1742E-02 | 2.4397E-01 | -1.7814E-01 |
| 9 | -1 | 2.578E-01 | -6.3614E-01 | 6.3318E-01 | -3.57E-01 | 1.1654E-01 | -1.6691E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.76 | mm | 0.015 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.16 | mm | 0.0173 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.73 | mm | 0.0298 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.36 | mm | 0.0269 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.88 | mm | 0.015 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
