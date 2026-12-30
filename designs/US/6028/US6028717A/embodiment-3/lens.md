# Zoom lens, 6 elements, 2.4 to 13.5 mm, f/4.1 to 5.8

- lens: US6028717A/embodiment-3
- source: US6028717A
- example: TABLE 3 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.4 to 13.5
- f_number: 4.1 to 5.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 6 elements and 4
aspheric surfaces. The focal length is 2.4 to 13.5 mm at f/4.1 to 5.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d8 | d9 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 2.4 | 4.1 | 0.8 | 5.758 | 3.153 | 1 | 1.65546 |
| 2 | 5.6 | 4.9 | 5.326 | 0.9 | 3.888 | 2.72 | 1.658732 |
| 3 | 13.5 | 5.8 | 9.166 | 0.9 | 1.3 | 4.669 | 1.667359 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.05 | 0.55 | 1.8335 / 21 | element 1 |
| 2 | 8.281 | 1.1 | air |  |
| 3 | 9.452 | 2.003 | 1.7725 / 49.77 | element 2 |
| 4 | 1013.161 | d4 | air |  |
| 5 | 50.122 | 0.6 | 1.7725 / 49.77 | element 3 |
| 6 | 1.865 | 1.663 | air |  |
| 7 | -5.658 | 0.848 | 1.8335 / 21 | element 4, asphere |
| 8 | -4.823 | d8 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | 2.133 | 1.578 | 1.48749 / 70.44 | element 5 |
| 11 | -12.714 | 0.672 | air |  |
| 12 | 59.04 | 0.5 | 1.8335 / 21 | element 6, asphere |
| 13 | 5.804 | d13 | air | asphere |
| 14 | infinity | 4.2 | 1.5168 / 64.2 | filter and cover glass |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | -9.5052E-04 | 6.8934E-03 | -6.1552E-03 | 2.6096E-03 | -3.3565E-04 |
| 8 | 0 | -6.0651E-03 | 5.8394E-03 | -5.196E-03 | 1.9672E-03 | -2.5129E-04 |
| 12 | 0 | -5.9194E-02 | 5.3292E-03 | -8.2241E-03 | 3.7893E-03 | -1.0144E-03 |
| 13 | 0 | -4.2408E-02 | 1.3116E-02 | -8.2396E-03 | 4.6767E-03 | -9.5123E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.4 | mm | 0.045 | printed | TABLE 3 in text.md |
| f_2 | focal length | position 2 | 5.6 | mm | 0.045 | printed | TABLE 3 in text.md |
| f_3 | focal length | position 3 | 13.5 | mm | 0.045 | printed | TABLE 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The minus signs of the radii of surfaces 7, 8 and 11 are missing in the text of the patent. They
  were found by trying all combinations of signs: only this one gives the printed focal lengths at
  all three positions and leaves the picture in the same place (within 0.012 mm) while zooming.
- The focal length at the first position is printed as 2.4, rounded; the table gives 2.36, and so
  does the printed ratio of the second lens group in TABLE 11.
- The table was read by an AI from the text of the patent and traced before it was taken.
