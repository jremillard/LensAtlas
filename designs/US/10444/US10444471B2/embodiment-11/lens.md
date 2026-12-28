# Infrared lens, 7 elements, 3.84 mm, f/1.74

- lens: US10444471B2/embodiment-11
- source: US10444471B2
- example: Embodiment 11, TABLE-US-00030 in text.md
- type: infrared lens
- elements: 7
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 3.84
- f_number: 1.74
- half_field_deg: 35.7
- wavelength_um: 0.85
- reading: program

## Description

An infrared lens by LARGAN Precision Co., Ltd. from the patent "Image system lens assembly, image
capturing unit and electronic device". It has 7 elements and 14 aspheric surfaces. The focal length
is 3.84 mm at f/1.74, with a half field of 35.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.85 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.028 | air | stop |
| 2 | 10.773 | 0.172 | 1.619 / 23.5 | element 1, asphere |
| 3 | 13.245 | 0.102 | air | asphere |
| 4 | 2.31 | 0.727 | 1.536 / 56 | element 2, asphere |
| 5 | -7.537 | 0.093 | air | asphere |
| 6 | -18.972 | 0.217 | 1.645 / 19.5 | element 3, asphere |
| 7 | 5.039 | 0.421 | air | asphere |
| 8 | 13.808 | 0.396 | 1.645 / 19.5 | element 4, asphere |
| 9 | 10.228 | 0.399 | air | asphere |
| 10 | -11.363 | 0.559 | 1.536 / 56 | element 5, asphere |
| 11 | -2.022 | 0.02 | air | asphere |
| 12 | 2.462 | 0.426 | 1.645 / 19.5 | element 6, asphere |
| 13 | 1.881 | 0.945 | air | asphere |
| 14 | 3.152 | 0.343 | 1.567 / 30.2 | element 7, asphere |
| 15 | 1.361 | 0.4 | air | asphere |
| 16 | infinity | 0.11 | 1.51 / 64.2 |  |
| 17 | infinity | 0.02 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -90 | -4.3476E-02 | 3.2514E-02 | 1.8044E-02 | -2.3518E-02 | 1.2135E-02 | -3.1341E-03 | 0 |
| 3 | 24.78 | -9.6334E-02 | 1.3802E-01 | -8.2906E-02 | 4.0058E-02 | -7.4787E-03 | -1.2239E-03 | 0 |
| 4 | -0.3931 | -5.8074E-02 | 9.4171E-02 | -9.0646E-02 | 4.1808E-02 | -7.3805E-03 | 0 | 0 |
| 5 | -1 | -4.2722E-02 | -3.6418E-02 | 6.9053E-02 | -4.922E-02 | 2.1758E-02 | -4.3843E-03 | 0 |
| 6 | -76.089 | -4.8582E-02 | 3.5629E-02 | -1.0936E-02 | 3.1687E-02 | -1.9746E-02 | 3.8E-03 | 0 |
| 7 | -66.831 | 9.0039E-03 | 3.4348E-03 | -2.6602E-02 | 3.6923E-02 | -2.2295E-02 | 5.2648E-03 | 0 |
| 8 | 10.832 | -1.3527E-01 | 5.1732E-02 | -8.8109E-02 | 8.5054E-02 | -6.9986E-02 | 3.957E-02 | -8.4269E-03 |
| 9 | -31.83 | -1.1683E-01 | 6.1926E-02 | -5.2373E-02 | 2.2336E-02 | -2.3465E-03 | 2.4678E-04 | 1.2889E-04 |
| 10 | 10.801 | -2.0664E-02 | 3.6897E-02 | -1.8098E-02 | -1.348E-03 | 1.4198E-03 | 0 | 0 |
| 11 | -1.1808 | 1.9062E-02 | 2.1988E-02 | -2.4093E-02 | 1.9126E-02 | -1.1273E-02 | 3.2006E-03 | -3.0622E-04 |
| 12 | -0.12014 | -6.9035E-02 | 3.2335E-02 | -2.3157E-02 | 8.2877E-03 | -1.5846E-03 | 1.2663E-04 | 0 |
| 13 | -1.0208 | -1.0752E-01 | 6.5865E-02 | -3.753E-02 | 1.3324E-02 | -2.7962E-03 | 3.209E-04 | -1.5607E-05 |
| 14 | -1.8692 | -2.9222E-01 | 1.6105E-01 | -6.1555E-02 | 1.6046E-02 | -2.5995E-03 | 2.3901E-04 | -9.752E-06 |
| 15 | -1.1735 | -2.9991E-01 | 1.827E-01 | -7.516E-02 | 1.9621E-02 | -3.1289E-03 | 2.7456E-04 | -1.0025E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.84 | mm | 0.0154 | printed | TABLE-US-00030 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 90.81 | mm | 0.726 | printed | TABLE-US-00030 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.38 | mm | 0.027 | printed | TABLE-US-00030 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.15 | mm | 0.0492 | printed | TABLE-US-00030 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -63.95 | mm | 0.512 | printed | TABLE-US-00030 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.49 | mm | 0.0359 | printed | TABLE-US-00030 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -17.35 | mm | 0.139 | printed | TABLE-US-00030 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -4.53 | mm | 0.0362 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
