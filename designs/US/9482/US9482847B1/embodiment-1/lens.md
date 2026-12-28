# Miniature camera lens, 6 elements, 5.291 mm, f/1.4

- lens: US9482847B1/embodiment-1
- source: US9482847B1
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.291
- f_number: 1.4
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 5.291 mm at
f/1.4, with a half field of 36 degrees.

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
- Half field: 36 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.255231799 | 0.606 | 1.565 / 58 | element 1, asphere |
| 2 | 71.19250307 | 0.048 | air | asphere |
| 3 | infinity | 0.779 | air | stop |
| 4 | 6.079083591 | 0.457 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.866583348 | 0.556 | air | asphere |
| 6 | 10.20200107 | 2.014 | 1.565 / 58 | element 3, asphere |
| 7 | -2.869444336 | 0.494 | air | asphere |
| 8 | -1.06118402 | 0.628 | 1.565 / 58 | element 4, asphere |
| 9 | -1.641745207 | 0.05 | air | asphere |
| 10 | 2.301213082 | 1.095 | 1.565 / 58 | element 5, asphere |
| 11 | 5.617314102 | 0.986 | air | asphere |
| 12 | -3.175614787 | 0.479 | 1.583 / 30.2 | element 6, asphere |
| 13 | -28.20027299 | 0.3 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.13 |  |
| 15 | infinity | 0.271 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 2.63542 | -1.929774E-03 | 1.05934E-04 | -6.252834E-05 | -1.162103E-06 | 0 | 0 |
| 2 | -44.57762 | 6.768194E-04 | 1.070392E-03 | -2.356378E-04 | 3.5982E-05 | 0 | 0 |
| 4 | -46.04555 | -1.480874E-02 | -2.201509E-03 | 9.922395E-04 | -2.06067E-04 | 0 | 0 |
| 5 | -6.932651 | -9.429077E-03 | 1.285035E-03 | -2.588209E-04 | 4.991796E-06 | 0 | 0 |
| 6 | -50 | -2.913443E-03 | -7.601389E-04 | 1.404797E-04 | -5.568198E-05 | 0 | 0 |
| 7 | -3.076359 | -1.258237E-02 | 2.237482E-03 | 1.225744E-04 | -3.42043E-05 | 0 | 0 |
| 8 | -2.756657 | -2.569286E-03 | 4.972677E-04 | 2.493365E-04 | -3.335771E-05 | 0 | 0 |
| 9 | -3.279453 | -6.96965E-03 | -1.216002E-04 | 1.617237E-05 | -3.93832E-06 | 0 | 0 |
| 10 | -5.716761 | -6.411949E-03 | -5.364741E-04 | -4.025565E-05 | 1.545342E-05 | -2.219056E-07 | -3.868807E-08 |
| 11 | -23.85377 | -2.01907E-02 | -4.749095E-04 | 3.458499E-04 | -3.21501E-05 | 2.3738E-06 | -1.041595E-07 |
| 12 | -0.227742 | -1.868726E-03 | 1.280191E-03 | -3.395867E-05 | 6.555775E-06 | -9.169562E-07 | 2.985638E-08 |
| 13 | 22.51364 | 9.919009E-03 | 1.320671E-03 | -6.754709E-04 | 8.735977E-05 | -4.931073E-06 | 1.025356E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.291 | mm | 0.0212 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.984 | mm | 0.0639 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.841 | mm | 0.0707 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.197 | mm | 0.0336 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.717 | mm | 0.0697 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6.164 | mm | 0.0493 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -6.182 | mm | 0.0495 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 36 deg | 3.913 | mm | 0.0783 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, aspheric terms.
