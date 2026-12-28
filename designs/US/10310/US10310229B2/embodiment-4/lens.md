# Miniature camera lens, 6 elements, 3.97 mm, f/2.19

- lens: US10310229B2/embodiment-4
- source: US10310229B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.97
- f_number: 2.19
- half_field_deg: 37.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 3.97 mm at f/2.19, with a half field of 37.8 degrees.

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
- Half field: 37.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.371 | 0.25 | 1.66 / 20.3 | element 1, asphere |
| 2 | 1.935 | 0.52 | air | asphere |
| 3 | infinity | -0.303 | air | stop |
| 4 | 1.354 | 0.571 | 1.544 / 55.9 | element 2, asphere |
| 5 | 55.126 | 0.05 | air | asphere |
| 6 | 27.669 | 0.25 | 1.66 / 20.3 | element 3, asphere |
| 7 | 7.749 | 0.587 | air | asphere |
| 8 | 6.995 | 0.256 | 1.66 / 20.3 | element 4, asphere |
| 9 | 5.655 | 0.363 | air | asphere |
| 10 | 20.562 | 0.396 | 1.66 / 20.3 | element 5, asphere |
| 11 | -170.935 | 0.298 | air | asphere |
| 12 | -23.143 | 0.698 | 1.534 / 55.9 | element 6, asphere |
| 13 | 2.374 | 0.28 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.229 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -4.4632 | -8.2039E-02 | -8.3261E-03 | -5.1068E-03 | 3.0818E-02 | -1.959E-02 | 3.7912E-03 | 0 |
| 2 | -6.2829 | -7.6584E-02 | -5.0433E-02 | 5.5294E-02 | 1.224E-02 | -3.2982E-02 | 1.2602E-02 | -1.2426E-03 |
| 4 | -0.82814 | 1.1492E-02 | -2.3768E-02 | 2.0645E-01 | -5.2246E-01 | 6.4882E-01 | -3.4706E-01 | 0 |
| 5 | -89.985 | -8.4325E-02 | 2.0556E-01 | -4.4772E-01 | 6.3741E-01 | -5.3268E-01 | 1.4157E-01 | 0 |
| 6 | -1.1984 | -1.4215E-01 | 3.0739E-01 | -5.0585E-01 | 8.318E-01 | -7.6074E-01 | 2.9886E-01 | 0 |
| 7 | -56.987 | -3.2123E-02 | 1.7934E-01 | -2.7386E-01 | 6.4848E-01 | -7.5969E-01 | 4.2527E-01 | 0 |
| 8 | -76.687 | -1.7719E-01 | 2.6932E-01 | -1.0744E+00 | 2.3024E+00 | -3.0798E+00 | 2.1723E+00 | -6.4332E-01 |
| 9 | 15.138 | -2.243E-01 | 2.6102E-01 | -5.8658E-01 | 7.1355E-01 | -5.007E-01 | 1.4773E-01 | 0 |
| 10 | -50 | -1.7872E-01 | 1.3463E-01 | -6.3432E-03 | -5.3163E-01 | 7.9132E-01 | -4.9988E-01 | 1.1703E-01 |
| 11 | -1 | -2.1011E-01 | 4.1603E-01 | -5.7369E-01 | 4.3346E-01 | -1.9472E-01 | 4.8598E-02 | -5.1073E-03 |
| 12 | -78.366 | -3.0588E-01 | 3.5337E-01 | -2.6461E-01 | 1.1235E-01 | -2.584E-02 | 3.0017E-03 | -1.3665E-04 |
| 13 | -15.007 | -7.4964E-02 | 3.91E-02 | -1.688E-02 | 4.4952E-03 | -7.4417E-04 | 6.8519E-05 | -2.6161E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.97 | mm | 0.0159 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -20.64 | mm | 0.165 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.54 | mm | 0.0203 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -16.38 | mm | 0.131 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -48.4 | mm | 0.387 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 27.82 | mm | 0.223 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
