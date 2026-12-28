# Miniature camera lens, 4 elements, 3.03 mm, f/2.8

- lens: US8670189B2/embodiment-1
- source: US8670189B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.03
- f_number: 2.8
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 3.03 mm at f/2.8, with a
half field of 36 degrees.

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
- Half field: 36.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.82603 | 0.367 | 1.544 / 55.9 | element 1, asphere |
| 2 | -19.1374 | 0.001 | air | asphere |
| 3 | infinity | 0.618 | air | stop |
| 4 | -0.83852 | 0.25 | 1.634 / 23.8 | element 2, asphere |
| 5 | -1.67525 | 0.07 | air | asphere |
| 6 | 13.8313 | 0.706 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.04734 | 0.07 | air | asphere |
| 8 | 1.15431 | 0.28 | 1.544 / 55.9 | element 4, asphere |
| 9 | 0.64453 | 0.7 | air | asphere |
| 10 | infinity | 0.3 | 1.516 / 64.1 |  |
| 11 | infinity | 0.742 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.18305 | -3.02068E-02 | -1.34662E-01 | -1.08308E-01 | -3.67931E-01 | -8.74688E-02 | 0 | 0 |
| 2 | -1 | -1.54181E-01 | -1.35785E-01 | -3.23707E-01 | -1.60334E-01 | 1.20473E+00 | 0 | 0 |
| 4 | -1.13759 | -1.73285E-01 | 1.33862E-01 | 9.08255E-01 | 1.01176E-01 | -3.47783E+00 | 2.5951E+00 | 3.14651E+00 |
| 5 | 0.494964 | -1.573E-01 | 3.84218E-01 | 7.91611E-02 | -1.366E-01 | -8.72088E-02 | 1.57481E-01 | 2.86741E-02 |
| 6 | -50 | 2.04472E-02 | -1.26136E-02 | 5.6351E-03 | 4.57225E-03 | 1.56416E-03 | 8.15695E-04 | -7.80344E-04 |
| 7 | -6.87621 | -6.20813E-03 | -1.60972E-02 | -1.60143E-03 | 5.66629E-03 | 4.17549E-03 | 1.4927E-03 | -8.17716E-04 |
| 8 | -3.84277 | -2.53831E-01 | 3.44144E-02 | 2.05944E-03 | -7.11101E-03 | -2.29459E-03 | -8.48376E-04 | 9.11767E-04 |
| 9 | -3.78969 | -1.90994E-01 | 5.53886E-02 | -1.07855E-02 | -2.25922E-03 | 5.57507E-04 | 1.875E-04 | -6.26653E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.03 | mm | 0.0121 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.08 | mm | 0.0246 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.82 | mm | 0.0146 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.33 | mm | 0.0266 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
