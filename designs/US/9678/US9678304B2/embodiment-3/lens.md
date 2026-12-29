# Miniature camera lens, 5 elements, 3.036 mm, f/1.6

- lens: US9678304B2/embodiment-3
- source: US9678304B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.036
- f_number: 1.6
- half_field_deg: 54.672
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology from the patent "Optical image
capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.036 mm at
f/1.6.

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
- Half field: 54.672 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.40014 | 0.562481 | 1.565 / 54.5 | element 1, asphere |
| 2 | 5.32312 | 0.221589 | air | asphere |
| 3 | infinity | 0.141937 | air | stop |
| 4 | -12.7185 | 0.358291 | 1.565 / 58 | element 2, asphere |
| 5 | -16.5654 | 0.081648 | air | asphere |
| 6 | 7.58038 | 0.459422 | 1.565 / 58 | element 3, asphere |
| 7 | -6.64867 | 0.252933 | air | asphere |
| 8 | -2.13045 | 1.468495 | 1.565 / 58 | element 4, asphere |
| 9 | -1.0182 | 0.05 | air | asphere |
| 10 | 1.80054 | 0.599696 | 1.65 / 21.4 | element 5, asphere |
| 11 | 0.77866 | 0.8 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.244325 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -2.36482 | 2.65527E-02 | 1.10284E-02 | -1.27974E-02 | 1.37988E-02 | -7.74845E-03 | 1.72982E-03 |
| 2 | 15.179105 | 1.13101E-02 | -7.20601E-02 | 1.47217E-01 | -1.8338E-01 | 1.10288E-01 | -2.58269E-02 |
| 4 | 16.097283 | -6.78117E-02 | 5.63931E-02 | -1.23412E-01 | 7.7054E-02 | 3.26118E-03 | -3.95173E-02 |
| 5 | 50 | -1.63537E-01 | -5.82329E-02 | 1.71924E-01 | -1.66822E-01 | 5.07795E-02 | -1.42915E-02 |
| 6 | -37.909533 | -1.56886E-01 | -3.8479E-02 | -5.36489E-02 | 2.66998E-02 | 9.36045E-02 | -1.10559E-01 |
| 7 | -50 | -3.9527E-02 | -5.71718E-02 | -4.97798E-02 | 3.59219E-02 | 8.30722E-03 | -1.11254E-02 |
| 8 | 1.009196 | 2.74683E-02 | -2.67515E-02 | -5.60811E-02 | 2.03401E-02 | 1.87968E-02 | -7.45733E-03 |
| 9 | -2.043093 | -1.63499E-02 | -1.16028E-02 | -1.65105E-03 | 1.04787E-03 | 1.25096E-06 | -1.8857E-05 |
| 10 | -16.638579 | -1.64322E-02 | -1.07344E-02 | 3.14226E-03 | -4.3357E-04 | 2.32629E-05 | 2.27622E-07 |
| 11 | -4.214804 | -3.1238E-02 | 5.64735E-03 | -6.93053E-04 | 2.18584E-05 | 2.03029E-06 | -1.19686E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.036 | mm | 0.0121 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.20853 | mm | 0.0577 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -100 | mm | 0.8 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.32321 | mm | 0.0506 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.32878 | mm | 0.0186 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.72682 | mm | 0.0218 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number.
- Field: the table prints this angle (HAF). The axis of the plots stops at 50 degrees.
