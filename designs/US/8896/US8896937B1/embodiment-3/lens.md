# Miniature camera lens, 4 elements, 1.36 mm, f/2.05

- lens: US8896937B1/embodiment-3
- source: US8896937B1
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.36
- f_number: 2.05
- half_field_deg: 44
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens assembly
and image capturing device". It has 4 elements and 8 aspheric surfaces. The focal length is 1.36 mm
at f/2.05, with a half field of 44 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.015 | air | stop |
| 2 | 1.461 | 0.389 | 1.544 / 55.9 | element 1, asphere |
| 3 | -1.028 | 0.162 | air | asphere |
| 4 | -0.465 | 0.2 | 1.634 / 23.8 | element 2, asphere |
| 5 | -0.892 | 0.03 | air | asphere |
| 6 | -1.006 | 0.327 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.591 | 0.03 | air | asphere |
| 8 | 0.482 | 0.22 | 1.544 / 55.9 | element 4, asphere |
| 9 | 0.37 | 0.35 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 0.268 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -5.6662 | -6.6618E-01 | 5.4429E+00 | -8.9886E+01 | 1.9732E+02 | 0 | 0 | 0 |
| 3 | -5.0331 | -1.9616E+00 | -1.8412E+00 | 1.3897E+01 | -1.2404E+02 | 4.7961E+02 | 0 | 0 |
| 4 | -12.165 | -1.2488E+01 | 1.4117E+02 | -1.0931E+03 | 5.1469E+03 | -1.2079E+04 | 1.0844E+04 | 0 |
| 5 | -21.728 | 7.4357E-01 | -1.8092E+01 | 1.37E+02 | -5.696E+02 | 1.1588E+03 | -8.4383E+02 | 0 |
| 6 | 0.98523 | 7.1104E+00 | -5.9925E+01 | 3.3556E+02 | -1.2327E+03 | 2.8809E+03 | -3.9373E+03 | 2.4258E+03 |
| 7 | -4.8872 | -2.4021E+00 | 2.6215E+01 | -1.6375E+02 | 6.0819E+02 | -1.2467E+03 | 1.3349E+03 | -5.9596E+02 |
| 8 | -5.2498 | 2.5747E-01 | -4.5027E+00 | 1.1399E+01 | -1.3277E+01 | 7.7493E+00 | 1.9428E+00 | 7.6332E-02 |
| 9 | -3.1783 | -4.917E-01 | -3.6422E-01 | 1.9699E+00 | -3.0615E+00 | 2.5809E+00 | -1.1949E+00 | 2.3454E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.36 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.17 | mm | 0.00936 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -1.87 | mm | 0.015 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.06 | mm | 0.0165 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -9.58 | mm | 0.0766 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
