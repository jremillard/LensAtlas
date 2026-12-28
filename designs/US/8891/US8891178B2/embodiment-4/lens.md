# Infrared lens, 4 elements, 5.56 mm, f/2.6

- lens: US8891178B2/embodiment-4
- source: US8891178B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 5.56
- f_number: 2.6
- half_field_deg: 26.6
- wavelength_um: 0.8
- reading: program

## Description

An infrared lens by Largan Precision Co., Ltd. from the patent "Optical lens system". It has 4
elements and 8 aspheric surfaces. The focal length is 5.56 mm at f/2.6, with a half field of 26.6
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.8 um.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.0326 | 0.87 | 1.537 | element 1, asphere |
| 2 | 6.8818 | 1.028 | air | asphere |
| 3 | infinity | 0.299 | air | stop |
| 4 | -1.86919 | 1.5 | 1.537 | element 2, asphere |
| 5 | -3.9131 | 0.1 | air | asphere |
| 6 | 2.27331 | 2.5 | 1.537 | element 3, asphere |
| 7 | -2.16267 | 0.254 | air | asphere |
| 8 | -1.48522 | 1.752 | 1.617 | element 4, asphere |
| 9 | -4.4671 | 2 | air | asphere |
| 10 | infinity | 0.55 | 1.51 |  |
| 11 | infinity | 1.418 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1 | 1.78324E-02 | -2.77198E-04 | 3.29023E-04 | -4.88075E-05 | 0 | 0 |
| 2 | -10 | 3.82209E-02 | -3.23085E-03 | 3.79112E-03 | -1.35041E-03 | 0 | 0 |
| 4 | -1.00535 | 5.16948E-02 | -4.2372E-02 | 3.07797E-02 | -2.54888E-02 | 1.22684E-02 | -2.95526E-03 |
| 5 | -6.75526 | -1.8161E-02 | -5.14452E-03 | 2.32904E-03 | -1.04853E-03 | 2.31955E-04 | -2.47721E-05 |
| 6 | -1.3728 | -1.61955E-02 | 3.58924E-03 | -6.47963E-04 | 3.14972E-05 | 0 | 0 |
| 7 | -3.0124 | 4.95083E-03 | 1.9862E-03 | -6.2584E-04 | 5.14454E-05 | 0 | 0 |
| 8 | -1.90063 | 2.75789E-02 | -2.92114E-03 | 2.177E-04 | 1.54204E-06 | 0 | 0 |
| 9 | -7.27942 | 1.48217E-02 | 1.15813E-03 | -2.40348E-04 | 7.97357E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.56 | mm | 0.0222 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.96 | mm | 0.0717 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.65 | mm | 0.0372 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 66.97 | mm | 0.536 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.57 | mm | 0.0206 | printed | TABLE-US-00009 or the text next to it |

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
- Indices and focal lengths are for 800 nm; no Abbe numbers are printed.
