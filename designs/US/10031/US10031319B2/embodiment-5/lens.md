# Miniature camera lens, 6 elements, 2.748 mm, f/1.2

- lens: US10031319B2/embodiment-5
- source: US10031319B2
- example: Embodiment 5, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.748
- f_number: 1.2
- half_field_deg: 42.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 2.748 mm at
f/1.2, with a half field of 42.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.502 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 301.1005645 | 6.269 | 1.565 / 58 | element 1, asphere |
| 2 | 5.745752053 | 2.723 | air | asphere |
| 3 | -7.005570118 | 5.462 | 1.607 / 26.6 | element 2, asphere |
| 4 | -9.60247717 | 0.168 | air | asphere |
| 5 | 33.6103138 | 10.572 | 1.565 / 58 | element 3, asphere |
| 6 | -5.750317233 | 0.626 | air | asphere |
| 7 | infinity | 0.583 | air | stop |
| 8 | 16.70367554 | 1.739 | 1.565 / 58 | element 4, asphere |
| 9 | -3.174828555 | 0.306 | air | asphere |
| 10 | 4.155376012 | 0.494 | 1.661 / 20.4 | element 5, asphere |
| 11 | 1.603432149 | 0.299 | air | asphere |
| 12 | 14.30984853 | 3.79 | 1.565 / 58 | element 6, asphere |
| 13 | -5.64744044 | 0.45 | air | asphere |
| 14 | infinity | 0.85 | 1.517 / 64.13 |  |
| 15 | infinity | 0.525 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -50 | -1.31486E-05 | -3.368157E-07 | 3.136086E-08 | -4.570991E-10 |
| 2 | -2.176461 | 1.259804E-03 | -1.652464E-05 | 2.866786E-06 | 6.786929E-09 |
| 3 | -3.64233 | 2.856209E-05 | -1.275345E-05 | 7.26818E-07 | 8.281181E-08 |
| 4 | -9.521802 | 3.01634E-04 | 6.088444E-05 | -3.856433E-07 | 2.38351E-08 |
| 5 | 50 | 4.718922E-04 | 3.89637E-05 | 1.349286E-06 | -1.195769E-07 |
| 6 | -8.665822 | -1.233495E-03 | 2.950482E-04 | -2.720709E-05 | 7.861083E-07 |
| 8 | 25.91089 | 8.275085E-03 | -3.162059E-04 | 5.164484E-05 | -2.673381E-06 |
| 9 | -12.13131 | 4.713512E-03 | -1.890321E-04 | 7.74684E-05 | -7.06937E-06 |
| 10 | -21.69093 | -2.158061E-02 | 1.930925E-04 | 5.233327E-04 | -4.512367E-05 |
| 11 | -4.504733 | -2.440822E-02 | 4.584204E-03 | 2.340526E-05 | -1.934626E-05 |
| 12 | -49.02239 | 1.307025E-02 | 1.11152E-03 | 8.634561E-06 | -2.523925E-05 |
| 13 | -24.9049 | 1.829504E-02 | 1.381955E-03 | 1.157153E-03 | -2.153835E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.748 | mm | 0.011 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -10.41 | mm | 0.0833 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -209.59 | mm | 1.68 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.6 | mm | 0.0768 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.86 | mm | 0.0389 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.24 | mm | 0.0339 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 7.67 | mm | 0.0614 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful values** `f_element2` (calculated -207.62), `f_element5` (calculated -4.2796): focal
  length is at the 555 nm reference wavelength while the printed index is d line; at 555 nm the
  thick-lens value agrees.
