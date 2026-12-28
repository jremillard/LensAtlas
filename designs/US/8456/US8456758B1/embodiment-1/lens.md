# Miniature camera lens, 5 elements, 3.47 mm, f/2.46

- lens: US8456758B1/embodiment-1
- source: US8456758B1
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.47
- f_number: 2.46
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.47 mm at f/2.46, with a half field
of 39 degrees.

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
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.11 | air | stop |
| 2 | 1.9103 | 0.474 | 1.535 / 56.3 | element 1, asphere |
| 3 | 10.006 | 0.09 | air | asphere |
| 4 | 4.5813 | 0.24 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.13072 | 0.209 | air | asphere |
| 6 | 3.5713 | 0.419 | 1.535 / 56.3 | element 3, asphere |
| 7 | 19.9398 | 0.369 | air | asphere |
| 8 | -1.04456 | 0.361 | 1.535 / 56.3 | element 4, asphere |
| 9 | -1.09515 | 0.042 | air | asphere |
| 10 | 1.19466 | 0.721 | 1.535 / 56.3 | element 5, asphere |
| 11 | 1.06391 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.825 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.426527 | -8.57719E-03 | -4.94448E-03 | -1.02706E-01 | 1.50728E-01 | -1.80996E-01 | -2.10085E-02 | 0 |
| 3 | 14.3813 | -1.35316E-01 | 8.7008E-02 | -1.63315E-01 | -6.22715E-02 | -2.63369E-02 | 6.91512E-03 | 0 |
| 4 | -20.9746 | -2.44794E-01 | 4.43805E-01 | -4.98963E-01 | 8.90988E-02 | 2.18251E-02 | 1.65083E-03 | 0 |
| 5 | -12.9414 | -1.26425E-01 | 3.19112E-01 | -3.05388E-01 | 1.13319E-01 | 1.53085E-02 | -3.67513E-02 | 0 |
| 6 | -31.5158 | -1.14787E-01 | -9.34186E-02 | 1.55311E-01 | 6.31904E-02 | -2.78326E-01 | 3.43775E-01 | -1.61568E-01 |
| 7 | -54.5984 | -3.38463E-02 | -1.49161E-01 | 1.37974E-01 | -3.69767E-02 | -4.38131E-03 | -4.26376E-03 | 0 |
| 8 | -6.63394 | 1.09953E-01 | -4.43842E-01 | 4.44819E-01 | -1.51132E-01 | 1.37147E-02 | -1.11709E-02 | -2.06352E-03 |
| 9 | -0.499651 | 1.26772E-01 | -1.28514E-01 | 4.91833E-02 | 6.28592E-02 | -7.14832E-03 | -1.98079E-02 | 6.40886E-03 |
| 10 | -6.23315 | -1.50207E-01 | 5.35421E-02 | -1.25285E-02 | 1.65473E-03 | 5.12935E-04 | -1.84644E-04 | 1.2559E-05 |
| 11 | -4.28872 | -8.28257E-02 | 2.92006E-02 | -7.98614E-03 | 1.52709E-03 | -1.77843E-04 | 9.56474E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.47 | mm | 0.0139 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.33 | mm | 0.0346 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.38 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.07 | mm | 0.0646 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 28.47 | mm | 0.228 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 19.74 | mm | 0.158 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
