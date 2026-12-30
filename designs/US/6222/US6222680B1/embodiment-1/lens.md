# Zoom projection lens, 13 elements, 1.0003 to 1.2004 mm, f/1.73

- lens: US6222680B1/embodiment-1
- source: US6222680B1
- example: Embodiment 1, tables 1 and 2, in text.md
- type: zoom projection lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1.0003 to 1.2004
- f_number: 1.73
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom projection lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens". It has 13
elements with spherical surfaces only. The focal length is 1.0003 to 1.2004 mm at f/1.73. The table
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
| 1 | 1.0003 | 79.73 | 1.73 | 0.38237 | 0.52999 | 0.42139 | 0.23577 | 0.1630634 |
| 2 | 1.0954 | 79.73 | not given | 0.32413 | 0.4429 | 0.51592 | 0.28658 | 0.1655173 |
| 3 | 1.2004 | 79.73 | not given | 0.27477 | 0.34283 | 0.60916 | 0.34276 | 0.1684967 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.3743 | 0.20826 | 1.51872 / 64.2 | element 1 |
| 2 | -4.6714 | 0.00592 | air |  |
| 3 | 4.3199 | 0.06705 | 1.51872 / 64.2 | element 2 |
| 4 | 0.8048 | 0.33487 | air |  |
| 5 | -1.1846 | 0.05325 | 1.64268 / 44.9 | element 3 |
| 6 | 2.1833 | d6 | air |  |
| 7 | -10.3106 | 0.12425 | 1.83945 / 42.7 | element 4 |
| 8 | -1.6691 | 0.00592 | air |  |
| 9 | 1.6404 | 0.17355 | 1.83932 / 37.2 | element 5 |
| 10 | -3.819 | 0.02679 | air |  |
| 11 | -2.2769 | 0.0493 | 1.52033 / 58.9 | element 6 |
| 12 | 2.2769 | d12 | air |  |
| 13 | 1.9105 | 0.03944 | 1.85503 / 23.9 | element 7 |
| 14 | 0.9219 | 0.20215 | 1.71615 / 53.9 | element 8 |
| 15 | -2.7487 | d15 | air |  |
| 16 | 1.3328 | 0.03353 | 1.85503 / 23.9 | element 9 |
| 17 | 0.8882 | d17 | air |  |
| 18 | -0.7145 | 0.04142 | 1.85503 / 23.9 | element 10 |
| 19 | 1.8556 | 0.24139 | 1.62286 / 60.3 | element 11 |
| 20 | -0.96 | 0.00592 | air |  |
| 21 | 4.698 | 0.16566 | 1.85503 / 23.9 | element 12 |
| 22 | -2.0063 | 0.05305 | air |  |
| 23 | 3.1562 | 0.12622 | 1.83932 / 37.2 | element 13 |
| 24 | -6.2271 | 0.40666 | air |  |
| 25 | infinity | 0.40666 | air | filters and prism as one block |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_group1 | focal length of group 1 divided by the focal length of the lens at position 1 | surfaces 1 to 6 | -0.89 |  | 0.012 | printed | table 7 in text.md |
| f_group2 | focal length of group 2 divided by the focal length of the lens at position 1 | surfaces 7 to 12 | 1.35 |  | 0.012 | printed | table 7 in text.md |
| f_group5 | focal length of group 5 divided by the focal length of the lens at position 1 | surfaces 18 to 26 | 1.39 |  | 0.012 | printed | table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Misprints corrected:** the radius of surface 5 is printed as -1.8146. With -1.1846 the focal
  length becomes 1.000 as in the other embodiments, the image stays at the same place at all three
  positions to 0.00001, and the first group has the printed focal length of -0.89. In the text the
  radius of surface 1 reads "3,3743" and the thickness of surface 4 "033487"; they are taken as
  3.3743 and 0.33487.
- Field: not given in the text. The numbers are for a focal length of about 1 at the wide end; the
  text names mm. The table prints a "conjugate distance" for the wide end. It is taken here as the
  distance from the screen to surface 1. The angle and the size of the picture are not given.
- The table was read by an AI from the text of the patent and traced before it was taken.
