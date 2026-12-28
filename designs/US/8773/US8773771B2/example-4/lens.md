# Miniature camera lens, 4 elements, 3 mm, f/2.3

- lens: US8773771B2/example-4
- source: US8773771B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3
- f_number: 2.3
- half_field_deg: 37.57
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image pickup optical system and
image pickup apparatus using the same". It has 4 elements and 7 aspheric surfaces. The focal length
is 3 mm at f/2.3, with a half field of 37.57 degrees.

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
- Half field: 37.57 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.04 | air | stop |
| 2 | 2.229 | 0.76 | 1.53368 / 55.9 | element 1, asphere |
| 3 | -1.462 | 0.05 | air | asphere |
| 4 | -3.353 | 0.4 | 1.58366 / 30.31 | element 2, asphere |
| 5 | 2.059 | 0.44 | air | asphere |
| 6 | -3.764 | 0.72 | 1.53368 / 55.9 | element 3, asphere |
| 7 | -0.621 | 0.11 | air | asphere |
| 8 | -7.309 | 0.4 | 1.53368 / 55.9 | element 4 |
| 9 | 0.798 | 0.68 | air | asphere |
| 10 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 11 | infinity | 0.29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.518 | -8.11644E-02 | -4.15925E-02 | -2.31418E-01 | 9.92807E-02 | -3.66576E-02 | 0 | 0 |
| 3 | -10.897 | -3.59669E-01 | 3.53623E-01 | -2.22157E-01 | -2.26589E-02 | 2.56664E-02 | 0 | 0 |
| 4 | -61.18 | -2.58421E-01 | 1.56164E-01 | 2.41692E-01 | -6.76689E-02 | -6.45754E-02 | 0 | 0 |
| 5 | -12.189 | 5.49E-02 | -7.45769E-02 | 4.07218E-02 | 3.26149E-02 | -8.90966E-03 | 0 | 0 |
| 6 | -3.054 | -1.34017E-01 | 3.47204E-01 | -2.78789E-01 | 7.26807E-02 | 4.9126E-03 | 3.80187E-03 | -6.24376E-03 |
| 7 | -3.223 | -2.91587E-01 | 3.36957E-01 | -1.06202E-01 | 1.37025E-02 | 9.11053E-04 | 2.29848E-04 | 3.14798E-04 |
| 9 | -7.012 | -8.12111E-02 | 2.18012E-02 | -4.95386E-03 | 4.17679E-04 | -4.33456E-06 | -8.24676E-07 | -1.42705E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.57 deg | 2.291 | mm | 0.0458 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, aspheric
  terms.
