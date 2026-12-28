# Camera lens, 14 elements, 1 mm, f/1.9

- lens: US9405106B2/example-3
- source: US9405106B2
- example: Example 3, TABLE-US-00005 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.9
- half_field_deg: 23.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
14 elements with spherical surfaces only. The focal length is 1 mm at f/1.9, with a half field of
23.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.606922 | 0.18842 | 1.72916 / 54.68 | element 1 |
| 2 | 8.157619 | 0.00239 | air |  |
| 3 | 0.90967 | 0.18353 | 1.7245 / 28.78 | element 2 |
| 4 | 0.519612 | 0.13567 | air |  |
| 5 | 1.181706 | 0.04761 | 1.48001 / 83.08 | element 3 |
| 6 | 0.421895 | 0.04995 | air |  |
| 7 | 0.50616 | 0.1516 | 1.8 / 25 | element 4 |
| 8 | 0.679785 | 0.06204 | air |  |
| 9 | 4.061691 | 0.05309 | 1.48 / 83.08 | element 5 |
| 10 | 0.507099 | 0.12176 | air |  |
| 11 | -0.582935 | 0.11466 | 1.70251 / 54.92 | element 6 |
| 12 | -0.435007 | 0.01191 | air |  |
| 13 | -0.406533 | 0.12964 | 1.83 / 34.14 | element 7 |
| 14 | -0.720882 | 0.00238 | air |  |
| 15 | 1.196528 | 0.38108 | 1.497 / 81.54 | element 8 |
| 16 | -0.493049 | 0.04761 | 1.73839 / 42.49 | element 9 |
| 17 | -0.675628 | 0.11901 | air |  |
| 18 | infinity | 0.37775 | air | stop |
| 19 | -14.814242 | 0.15512 | 1.497 / 81.54 | element 10 |
| 20 | -0.555557 | 0.03571 | 1.82999 / 45 | element 11 |
| 21 | -1.022284 | 0.35361 | air |  |
| 22 | 1.49705 | 0.09801 | 1.497 / 81.54 | element 12 |
| 23 | 19.332403 | 0.04802 | air |  |
| 24 | 1.942221 | 0.0357 | 1.84999 / 43 | element 13 |
| 25 | 0.893047 | 0.27221 | air |  |
| 26 | 1.114884 | 0.21033 | 1.74277 / 47.94 | element 14 |
| 27 | -8.073153 | 0.23802 | air |  |
| 28 | infinity | 0.05475 | 1.51633 / 64.14 |  |
| 29 | infinity | 0.38402 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
