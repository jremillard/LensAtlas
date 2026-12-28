# Zoom lens, 5 elements, 10 to 9.79 mm, f/2.8

- lens: US10386605B2/embodiment-2
- source: US10386605B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 10 to 9.79
- f_number: 2.8
- half_field_deg: 14.1 to 13.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing assembly, image
capturing apparatus, and electronic device comprising five-lens system having inflection point". It
has 5 elements and 10 aspheric surfaces. The focal length is 10 to 9.79 mm at f/2.8, with a half
field of 14.1 to 13.9 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d5 |
|---|---|---|---|---|---|
| 1 | 10 | 2.8 | 14.1 | infinity | 0.375 |
| 2 | 9.79 | 2.8 | 13.9 | 400 | 0.428 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 5 | 1.847 / 23.8 |  |
| 2 | infinity | 1.426 | air |  |
| 3 | infinity | -0.726 | air | stop |
| 4 | 2.608 | 2.077 | 1.544 / 55.9 | element 1, asphere |
| 5 | -43.274 | d5 | air | asphere |
| 6 | -2.113 | 0.468 | 1.66 / 20.4 | element 2, asphere |
| 7 | -5.95 | 0.141 | air | asphere |
| 8 | 8.592 | 0.679 | 1.66 / 20.4 | element 3, asphere |
| 9 | -8.871 | 0.329 | air | asphere |
| 10 | -1.908 | 0.529 | 1.615 / 26 | element 4, asphere |
| 11 | -3.935 | 0.118 | air | asphere |
| 12 | 11.858 | 0.442 | 1.544 / 55.9 | element 5, asphere |
| 13 | 15.796 | 0.2 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.2 | air |  |
| 16 | infinity | 5.1 | 1.517 / 64.2 |  |
| 17 | infinity | 0.667 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 4 | 0.32369 | -2.2324E-03 | 1.1254E-04 | -1.9369E-04 | 4.889E-05 | -5.6958E-06 | 0 |
| 5 | 99 | 1.9004E-02 | -1.4428E-03 | 6.0405E-04 | -1.9373E-04 | 2.991E-04 | 0 |
| 6 | -13.081 | 7.5068E-02 | -6.2372E-02 | 2.9471E-02 | -6.4473E-03 | 5.0905E-04 | 0 |
| 7 | -46.138 | 2.8469E-01 | -3.6842E-01 | 3.0495E-01 | -1.7173E-01 | 5.9366E-02 | -8.8332E-03 |
| 8 | 27.888 | 7.8784E-02 | -2.3684E-01 | 2.2073E-01 | -1.278E-01 | 4.6476E-02 | -7.1898E-03 |
| 9 | 30.396 | -5.6339E-02 | -1.2101E-03 | 3.6543E-02 | -6.2712E-03 | -6.9518E-03 | 2.5174E-03 |
| 10 | -3.585 | 2.2869E-02 | -3.3768E-03 | 5.1575E-02 | -5.093E-02 | 1.8432E-02 | -2.8196E-03 |
| 11 | -13.708 | 3.1945E-02 | 4.0545E-02 | -6.4039E-02 | 3.4189E-02 | -8.6884E-03 | 8.665E-04 |
| 12 | -8.1028 | -1.086E-01 | 6.9059E-02 | -8.3131E-02 | 4.9523E-02 | -1.2168E-02 | 1.0877E-03 |
| 13 | 72.976 | -8.6809E-02 | 3.5208E-02 | -2.8802E-02 | 1.6372E-02 | -4.4883E-03 | 4.9911E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.6 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.22 | mm | 0.0418 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.72 | mm | 0.0538 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.69 | mm | 0.0535 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 84.15 | mm | 0.673 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 9.79 | mm | 0.0392 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: positions,
  thicknesses, object distance.
