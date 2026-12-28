# Miniature camera lens, 5 elements, 5.43 mm, f/2.83

- lens: US8335043B2/table-10
- source: US8335043B2
- example: Table 10, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.43
- f_number: 2.83
- half_field_deg: 39.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Image taking optical system". It
has 5 elements and 8 aspheric surfaces. The focal length is 5.43 mm at f/2.83, with a half field of
39.6 degrees.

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
- Half field: 39.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.988658 | 0.9 | 1.535 / 56.3 | element 1, asphere |
| 2 | 1.522449 | 2.66 | air | asphere |
| 3 | infinity | 0.102 | air | stop |
| 4 | 4.283176 | 0.524 | 1.514 / 56.8 | element 2, asphere |
| 5 | -24.578012 | 0.269 | air | asphere |
| 6 | 9.035901 | 1.312 | 1.58 / 53.7 | element 3 |
| 7 | -2.107013 | 0.243 | air |  |
| 8 | -2.134338 | 0.476 | 1.65 / 21.4 | element 4, asphere |
| 9 | 61.304907 | 0.835 | air | asphere |
| 10 | 1.912165 | 0.679 | 1.633 / 23.4 | element 5, asphere |
| 11 | 1.699974 | 0.8 | air | asphere |
| 12 | infinity | 0.376 | 1.517 / 64.2 |  |
| 13 | infinity | 0.765 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.577348 | -1.22174E-02 | -8.65641E-03 | 2.03421E-03 | -1.36269E-04 | 0 | 0 | 0 |
| 2 | -0.955247 | -1.84326E-02 | -8.733E-03 | 4.26018E-03 | 6.30886E-05 | 0 | 0 | 0 |
| 4 | -1.31617 | 9.99992E-03 | 6.77224E-03 | -1.47454E-03 | -4.9002E-03 | 2.45912E-02 | -2.07557E-02 | 5.25255E-03 |
| 5 | 36.2229 | 4.47757E-03 | 2.7695E-02 | -3.4848E-02 | 3.42719E-02 | -8.72849E-03 | 0 | 0 |
| 8 | 0.271295 | -4.46121E-02 | -9.17001E-03 | 9.7453E-03 | -4.59495E-04 | 0 | 0 | 0 |
| 9 | -79.8406 | -5.3906E-02 | 4.72297E-03 | -5.91008E-04 | 2.07288E-04 | 0 | 0 | 0 |
| 10 | -10.9161 | 6.89266E-03 | -1.75589E-03 | 8.85263E-04 | -4.48212E-04 | -2.34337E-05 | 9.27757E-06 | 0 |
| 11 | -12.9001 | -3.46137E-02 | 1.28913E-02 | -1.53535E-03 | -4.41584E-04 | 7.80879E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.43 | mm | 0.0217 | printed | TABLE-US-00010 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -37.09 | mm | 0.297 | printed | TABLE-US-00010 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 7.15 | mm | 0.0572 | printed | TABLE-US-00010 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.08 | mm | 0.0246 | printed | TABLE-US-00010 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.17 | mm | 0.0254 | printed | TABLE-US-00010 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 100.78 | mm | 0.806 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
