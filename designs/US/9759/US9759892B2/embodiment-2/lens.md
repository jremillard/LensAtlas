# Wide-angle lens, 5 elements, 3.58 mm, f/2.23

- lens: US9759892B2/embodiment-2
- source: US9759892B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.58
- f_number: 2.23
- half_field_deg: 56
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens assembly,
image capturing apparatus and electronic device". It has 5 elements and 8 aspheric surfaces. The
focal length is 3.58 mm at f/2.23, with a half field of 56 degrees.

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
- Half field: 56.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.172 | 0.6 | 1.544 / 55.9 | element 1, asphere |
| 2 | 2.237 | 1.679 | air | asphere |
| 3 | -81.211 | 3.2 | 1.633 / 23.4 | element 2, asphere |
| 4 | -22.777 | 0.221 | air | asphere |
| 5 | -60.848 | 0.715 | 1.544 / 55.9 | element 3, asphere |
| 6 | -4.461 | -0.261 | air | asphere |
| 7 | infinity | 3.167 | air | stop |
| 8 | 4.406 | 2.406 | 1.67 / 55.4 | element 4, asphere |
| 9 | -4.103 | 0.07 | air | asphere |
| 10 | -4.457 | 0.5 | 1.847 / 23.8 | element 5 |
| 11 | 131.425 | 1 | air |  |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 1 | air |  |
| 14 | infinity | 0.5 | 1.517 / 64.2 |  |
| 15 | infinity | 1.903 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1 | -2.9871E-03 | 5.4557E-04 | -3.272E-05 | 9.0508E-07 | -1.8707E-11 |
| 2 | -0.080977 | -3.9507E-03 | -9.1744E-04 | 1.8791E-04 | -1.5682E-05 | 0 |
| 3 | -37.545 | -1.9295E-03 | -1.9205E-03 | 3.9002E-04 | -7.7721E-05 | 0 |
| 4 | -98.219 | 1.9999E-02 | -3.1925E-03 | -6.7289E-04 | 2.7207E-04 | 4.3046E-18 |
| 5 | -98.1 | 2.2314E-02 | -4.0626E-03 | -9.8354E-04 | 3.0074E-04 | 0 |
| 6 | 0.84794 | -2.3057E-03 | 5.1223E-04 | -6.906E-04 | 9.4144E-05 | 0 |
| 8 | -0.71953 | -1.2818E-03 | 1.3794E-04 | -3.7006E-06 | 5.0076E-07 | 0 |
| 9 | -0.59365 | 1.6116E-03 | -1.139E-04 | 1.9793E-05 | -1.2919E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.58 | mm | 0.0143 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.6 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 48.98 | mm | 0.392 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.81 | mm | 0.0705 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.58 | mm | 0.0286 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.08 | mm | 0.0406 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
