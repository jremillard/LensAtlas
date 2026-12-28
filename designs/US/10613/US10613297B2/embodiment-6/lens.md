# Miniature camera lens, 6 elements, 3.93 mm, f/1.65

- lens: US10613297B2/embodiment-6
- source: US10613297B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.93
- f_number: 1.65
- half_field_deg: 41.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing assembly,
imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 3.93 mm at f/1.65, with a half field of 41.2 degrees.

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
- Half field: 41.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.395 | air | stop |
| 2 | 2.064 | 0.604 | 1.535 / 56.3 | element 1, asphere |
| 3 | 13.942 | 0.15 | air | asphere |
| 4 | 31.744 | 0.241 | 1.671 / 19.5 | element 2, asphere |
| 5 | 6.234 | 0.351 | air | asphere |
| 6 | 12.281 | 0.545 | 1.671 / 19.5 | element 3, asphere |
| 7 | 19.059 | 0.161 | air | asphere |
| 8 | -6.488 | 0.85 | 1.53 / 55.8 | element 4, asphere |
| 9 | -1.726 | 0.054 | air | asphere |
| 10 | 10.61 | 0.871 | 1.671 / 19.5 | element 5, asphere |
| 11 | 4.777 | 0.81 | air | asphere |
| 12 | 9.72 | 0.35 | 1.671 / 19.5 | element 6, asphere |
| 13 | 2.068 | 0.3 | air | asphere |
| 14 | infinity | 0.15 | 1.517 / 64.2 |  |
| 15 | infinity | 0.131 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.044803 | -6.8954E-05 | 1.1455E-02 | -1.5824E-02 | 1.4981E-02 | -5.4757E-03 | 7.3752E-04 | 0 |
| 3 | -85.513 | -1.6917E-02 | 1.7874E-03 | 9.9155E-02 | -1.8341E-01 | 1.3924E-01 | -4.1187E-02 | 1.4349E-03 |
| 4 | -85.996 | -5.8152E-02 | 4.2897E-02 | 9.2309E-02 | -2.0786E-01 | 1.5468E-01 | -4.1826E-02 | 0 |
| 5 | -89.796 | -1.7141E-02 | 1.63E-02 | 6.1324E-02 | -1.3718E-01 | 1.0052E-01 | -2.7812E-02 | 0 |
| 6 | 83.966 | -1.2441E-01 | 1.6157E-01 | -4.5506E-01 | 6.6483E-01 | -5.6758E-01 | 2.5118E-01 | -4.6274E-02 |
| 7 | -90 | -1.004E-01 | 1.1789E-01 | -1.7733E-01 | 1.4015E-01 | -6.1452E-02 | 1.5328E-02 | -1.7008E-03 |
| 8 | 2.5855 | -5.9844E-02 | 1.176E-01 | -1.3776E-01 | 7.5999E-02 | -1.8126E-02 | 1.6032E-03 | 0 |
| 9 | -0.76758 | 4.1042E-02 | -7.5052E-02 | 9.6916E-02 | -9.4768E-02 | 5.4712E-02 | -1.7011E-02 | 2.2364E-03 |
| 10 | 28.918 | 1.5365E-02 | -4.6986E-02 | 2.641E-02 | -1.3206E-02 | 3.059E-03 | -2.3024E-04 | 0 |
| 11 | 1.6304 | -2.6335E-03 | -2.8439E-03 | -1.4366E-03 | 7.554E-04 | -1.4271E-04 | 1.2752E-05 | -4.5459E-07 |
| 12 | -5.3252 | -1.3418E-01 | 3.112E-02 | 5.9084E-03 | -3.9195E-03 | 7.3675E-04 | -6.3023E-05 | 2.0875E-06 |
| 13 | -0.56269 | -1.4589E-01 | 5.1295E-02 | -1.5663E-02 | 3.2746E-03 | -4.2785E-04 | 3.1028E-05 | -9.5633E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.93 | mm | 0.0157 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.45 | mm | 0.0356 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -11.61 | mm | 0.0929 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 49.87 | mm | 0.399 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.18 | mm | 0.0334 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -13.78 | mm | 0.11 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.99 | mm | 0.0319 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
