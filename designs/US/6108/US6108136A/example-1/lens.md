# Zoom lens, 11 elements, 29.0991 to 130.9896 mm, f/4.16 to 7.616

- lens: US6108136A/example-1
- source: US6108136A
- example: Example 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.0991 to 130.9896
- f_number: 4.16 to 7.616
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Wide-angle zoom lens system". It has 11
elements and 3 aspheric surfaces. The focal length is 29.0991 to 130.9896 mm at f/4.16 to 7.616. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d12 | d16 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 29.0991 | 4.16 | not given | 31.05 | 25.55 | 1 | 7.1325 | 38.388936 |
| 2 | 69.996 | 6.36 | not given | 15.8386 | 8.9689 | 2.7397 | 5.287 | 69.584889 |
| 3 | 130.9896 | 7.616 | not given | 11.7 | 1.5542 | 5.4679 | 2.165 | 107.036371 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 110.7772 | 6.3 | 1.6398 / 34.46 | element 1, asphere |
| 2 | -274.3206 | 0.1 | air |  |
| 3 | -515.1231 | 1.7 | 1.7725 / 49.6 | element 2, asphere |
| 4 | 25.3119 | d4 | air |  |
| 5 | 25.1865 | 8.15 | 1.6727 / 32.1 | element 3 |
| 6 | -81.6447 | 1.7 | 1.788 / 47.37 | element 4 |
| 7 | 25.3353 | d7 | air |  |
| 8 | 27.8579 | 1.5 | 1.84666 / 23.78 | element 5 |
| 9 | 14.8976 | 6.5 | 1.72916 / 54.68 | element 6 |
| 10 | 547.9666 | 0.15 | air |  |
| 11 | 20.1083 | 4.7 | 1.497 / 81.54 | element 7 |
| 12 | -116.0099 | d12 | air |  |
| 13 | infinity | 1.1 | air | stop |
| 14 | -78.1299 | 3.5 | 1.84666 / 23.78 | element 8 |
| 15 | -13.7842 | 1.44 | 1.801 / 34.97 | element 9 |
| 16 | 28.5044 | d16 | air |  |
| 17 | 119.3379 | 1.5 | 1.7725 / 49.6 | element 10 |
| 18 | 179.4146 | 0.15 | air | asphere |
| 19 | 17.3375 | 1.6 | 1.48749 / 70.23 | element 11 |
| 20 | 20.2679 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 2.8253E-06 | -7.7143E-09 | 2.7483E-12 | -4.9169E-16 | 0 |
| 3 | 0 | -1.9662E-06 | 1.318E-08 | -1.7285E-11 | 1.2484E-14 | 0 |
| 18 | 0 | 3.0957E-05 | 1.675E-07 | -9.5265E-10 | 1.2912E-11 | -1.9623E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.0991 | mm | 0.116 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.3898 | mm | 0.154 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 69.996 | mm | 0.28 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 69.587 | mm | 0.278 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 130.9896 | mm | 0.524 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 107.0427 | mm | 0.428 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The list of aspheric terms prints "2rd surface". It is the 3rd: the table marks surface 3 as
  aspheric, and only so the picture is sharp.
