# Infrared lens, 4 elements, 1.48 mm, f/2.05

- lens: US8730590B1/embodiment-11
- source: US8730590B1
- example: Embodiment 11, TABLE-US-00030 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 1.48
- f_number: 2.05
- half_field_deg: 43
- wavelength_um: 0.83
- reading: program

## Description

An infrared lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system". It has
4 elements and 8 aspheric surfaces. The focal length is 1.48 mm at f/2.05, with a half field of 43
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.83 um.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.379 | 0.426 | 1.616 | element 1, asphere |
| 2 | 1.275 | 0.264 | air | asphere |
| 3 | infinity | 0.081 | air | stop |
| 4 | 3.274 | 0.571 | 1.507 | element 2, asphere |
| 5 | -1.631 | 0.155 | air | asphere |
| 6 | -0.6 | 0.48 | 1.528 | element 3, asphere |
| 7 | -0.637 | 0.03 | air | asphere |
| 8 | 0.736 | 0.48 | 1.616 | element 4, asphere |
| 9 | 0.67 | 0.45 | air | asphere |
| 10 | infinity | 0.2 | 1.51 |  |
| 11 | infinity | 0.149 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.8175 | 2.944E-01 | 5.2624E-02 | 1.5661E-01 | -8.2634E-02 | 3.1994E-01 | 0 | 0 |
| 2 | -7.3405 | 9.1778E-01 | -1.0683E+00 | 5.183E+00 | -9.75E+00 | 3.6424E+00 | 0 | 0 |
| 4 | -1 | -2.8267E-01 | 1.4903E+00 | -1.8145E+01 | 8.363E+01 | -1.6675E+02 | 0 | 0 |
| 5 | 1.9072 | 2.7332E-01 | -1.8018E+00 | 4.8808E+00 | -7.4927E+00 | 3.2882E+00 | 0 | 0 |
| 6 | -7.2566 | -1.4192E+00 | 2.5032E+00 | -7.9163E+00 | 2.3346E+01 | -2.0352E+01 | 0 | 0 |
| 7 | -0.42852 | -2.1862E-01 | 4.0082E-01 | 7.511E-01 | -3.6589E+00 | 6.2653E+00 | 0 | 0 |
| 8 | -5.8834 | 2.9998E-01 | -2.1346E+00 | 5.4151E+00 | -7.4614E+00 | 5.7949E+00 | -2.3904E+00 | 3.9915E-01 |
| 9 | -2.4599 | -4.4843E-01 | 2.0428E-01 | 5.2293E-01 | -9.4715E-01 | 6.723E-01 | -2.3104E-01 | 3.1378E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.48 | mm | 0.006 | printed | TABLE-US-00030 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.24 | mm | 0.0179 | printed | TABLE-US-00030 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 49.34 | mm | 0.395 | printed | TABLE-US-00030 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.64 | mm | 0.0451 | printed | TABLE-US-00030 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.82 | mm | 0.0546 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: focal lengths of the
  elements, Abbe numbers, wavelength.
- The table prints no Abbe numbers; its last column is the focal length of each lens element.
- **Doubtful value** `f_element1` (calculated 48.8859): the printed element focal length 49.34 is
  not met (48.89 calculated); the element is weak, so the three-digit index and rounded radii shift
  it.
