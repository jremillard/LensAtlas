# Zoom projection lens, 13 elements, 0.99992 to 1.1999 mm, f/1.72

- lens: US6222680B1/embodiment-3
- source: US6222680B1
- example: Embodiment 3, tables 5 and 6, in text.md
- type: zoom projection lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 0.99992 to 1.1999
- f_number: 1.72
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom projection lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens". It has 13
elements with spherical surfaces only. The focal length is 0.99992 to 1.1999 mm at f/1.72. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | F-number | d6 | d12 | d15 | d17 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.99992 | 145.35 | 1.72 | 0.22867 | 0.26701 | 0.03377 | 0.27082 | 0.01300806 |
| 2 | 1.0949 | 145.35 | not given | 0.18198 | 0.17661 | 0.15214 | 0.28954 | 0.01437311 |
| 3 | 1.1999 | 145.35 | not given | 0.14169 | 0.08462 | 0.27638 | 0.29758 | 0.01603371 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.6994 | 0.17373 | 1.77621 / 49.6 | element 1 |
| 2 | -5.6994 | 0.00722 | air |  |
| 3 | 3.1799 | 0.05051 | 1.48915 / 70.2 | element 2 |
| 4 | 0.7929 | 0.31225 | air |  |
| 5 | -1.2444 | 0.04329 | 1.72311 / 29.5 | element 3 |
| 6 | 1.7908 | d6 | air |  |
| 7 | -102.4658 | 0.16055 | 1.85503 / 23.9 | element 4 |
| 8 | -1.6254 | 0.00722 | air |  |
| 9 | 1.2182 | 0.18529 | 1.83932 / 37.2 | element 5 |
| 10 | -84.8187 | 0.20998 | air |  |
| 11 | 12.315 | 0.03969 | 1.48915 / 70.2 | element 6 |
| 12 | 1.1139 | d12 | air |  |
| 13 | 0.9232 | 0.03969 | 1.85503 / 23.9 | element 7 |
| 14 | 0.6658 | 0.21709 | 1.48915 / 70.2 | element 8 |
| 15 | -2.1966 | d15 | air |  |
| 16 | 1.3148 | 0.03247 | 1.85503 / 23.9 | element 9 |
| 17 | 0.7928 | d17 | air |  |
| 18 | -0.5491 | 0.0469 | 1.85503 / 23.9 | element 10 |
| 19 | 3.5982 | 0.2764 | 1.59143 / 61.1 | element 11 |
| 20 | -0.7648 | 0.00722 | air |  |
| 21 | 19.3357 | 0.24275 | 1.77621 / 49.6 | element 12 |
| 22 | -1.3536 | 0.00722 | air |  |
| 23 | 3.9442 | 0.18862 | 1.85503 / 23.9 | element 13 |
| 24 | -3.9442 | 0.46902 | air |  |
| 25 | infinity | 1.11122 | 1.51825 / 64.1 | filters and prism as one block |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_group1 | focal length of group 1 divided by the focal length of the lens at position 1 | surfaces 1 to 6 | -0.84 |  | 0.012 | printed | table 7 in text.md |
| f_group2 | focal length of group 2 divided by the focal length of the lens at position 1 | surfaces 7 to 12 | 1.02 |  | 0.012 | printed | table 7 in text.md |
| f_group5 | focal length of group 5 divided by the focal length of the lens at position 1 | surfaces 18 to 26 | 1.19 |  | 0.012 | printed | table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: not given in the text. The numbers are for a focal length of about 1 at the wide end; the
  text names mm. The table prints a "conjugate distance" for the wide end. It is taken here as the
  distance from the screen to surface 1. The angle and the size of the picture are not given.
- The table was read by an AI from the text of the patent and traced before it was taken.
