# Zoom projection lens, 13 elements, 1 to 1.23 mm, f/1.74

- lens: US6480340B1/embodiment-4
- source: US6480340B1
- example: Table IV, in text.md
- type: zoom projection lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.23
- f_number: 1.74
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens". It has 13
elements with spherical surfaces only. The focal length is 1 to 1.23 mm. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d12 | d15 | d17 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.74 | 0.58994 | 0.31288 | 0.20874 | 0.27504 | 0.2520765 |
| 2 | 1.11 | not given | 0.49784 | 0.23374 | 0.3399 | 0.31512 | 0.2520706 |
| 3 | 1.23 | not given | 0.41627 | 0.15451 | 0.52617 | 0.28965 | 0.2520691 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.7305 | 0.14906 | 1.73688 / 54.3 | element 1 |
| 2 | -15.202 | 0.00589 | air |  |
| 3 | 3.0507 | 0.06676 | 1.51402 / 64.5 | element 2 |
| 4 | 0.896 | 0.34724 | air |  |
| 5 | -1.8474 | 0.05302 | 1.58352 / 39.6 | element 3 |
| 6 | 1.8771 | d6 | air |  |
| 7 | -16.5348 | 0.12174 | 1.76912 / 51.1 | element 4 |
| 8 | -2.2377 | 0.02057 | air |  |
| 9 | 1.6307 | 0.17279 | 1.83496 / 38.3 | element 5 |
| 10 | -10.8289 | 0.3811 | air |  |
| 11 | -2.1032 | 0.04909 | 1.49 / 61.2 | element 6 |
| 12 | 1.8833 | d12 | air |  |
| 13 | 4.178 | 0.03927 | 1.835 / 23.3 | element 7 |
| 14 | 1.0455 | 0.19288 | 1.82042 / 46 | element 8 |
| 15 | -2.1825 | d15 | air |  |
| 16 | 1.1186 | 0.03338 | 1.48998 / 56.9 | element 9 |
| 17 | 0.8428 | d17 | air |  |
| 18 | -0.7785 | 0.04123 | 1.83492 / 23.3 | element 10 |
| 19 | 3.5123 | 0.23039 | 1.49989 / 65 | element 11 |
| 20 | -0.958 | 0.00596 | air |  |
| 21 | 6.6266 | 0.16494 | 1.83502 / 30.3 | element 12 |
| 22 | -1.9 | 0.0059 | air |  |
| 23 | 3.6286 | 0.12567 | 1.83501 / 44.4 | element 13 |
| 24 | -5.1707 | 0.2 | air |  |
| 25 | infinity | 0.93858 | 1.51633 / 64.1 | prism as one block |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.008 | printed | Table IV, in text.md |
| f_group1 | focal length of group 1 divided by the focal length of the lens at the wide end | surfaces 1 to 6 | -1.19 |  | 0.011 | printed | below table 4 in text.md |
| f_group2 | focal length of group 2 divided by the focal length of the lens at the wide end | surfaces 7 to 12 | 1.67 |  | 0.011 | printed | below table 4 in text.md |
| f_group5 | focal length of group 5 divided by the focal length of the lens at the wide end | surfaces 18 to 26 | 1.57 |  | 0.011 | printed | below table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Misprints corrected:** the radius of surface 21 is printed as "66266" and the thickness of
  surface 2 as 0.0589. With 6.6266 and 0.00589 the focal length is 1.0000, the image stays at the
  same place at all three positions to 0.00001 and the groups have the printed focal lengths.
- The numbers are for a focal length of 1 at the wide end, as the printed ratios of the group focal
  lengths show. The distance to the screen is not printed; the lens is given here for a far screen.
- The F-number 1.74 is told in the text, for the wide end.
- The table was read by an AI from the text of the patent and traced before it was taken.
