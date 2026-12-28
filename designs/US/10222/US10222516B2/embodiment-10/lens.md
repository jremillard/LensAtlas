# Miniature camera lens, 5 elements, 3.3 mm, f/2.28

- lens: US10222516B2/embodiment-10
- source: US10222516B2
- example: Embodiment 10, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.3
- f_number: 2.28
- half_field_deg: 40.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Light blocking sheet, light
blocking element, optical element, imaging lens assembly and lens module". It has 5 elements and 10
aspheric surfaces. The focal length is 3.3 mm at f/2.28, with a half field of 40.4 degrees.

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
- Half field: 40.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.224 | air | stop |
| 2 | 1.226 | 0.412 | 1.544 / 55.9 | element 1, asphere |
| 3 | 7.602 | 0.101 | air | asphere |
| 4 | 10.744 | 0.205 | 1.661 / 20.4 | element 2, asphere |
| 5 | 2.825 | 0.306 | air | asphere |
| 6 | -13.901 | 0.233 | 1.661 / 20.4 | element 3, asphere |
| 7 | -23.338 | 0.524 | air | asphere |
| 8 | 11.306 | 0.453 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.273 | 0.318 | air | asphere |
| 10 | -3.636 | 0.271 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.261 | 0.4 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.331961 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.27802 | 7.5762E-03 | -2.0732E-02 | 8.155E-02 | -6.9242E-01 | 1.5115E+00 | -1.66E+00 | 0 |
| 3 | 2.4592 | -1.3668E-01 | 1.2707E-01 | 2.8112E-01 | -1.6619E+00 | 1.7795E+00 | -7.9517E-01 | 0 |
| 4 | -89.637 | -1.3286E-01 | 5.6211E-01 | 3.1724E-02 | -1.6589E+00 | 1.6245E+00 | 0 | 0 |
| 5 | -1.8997 | -6.2324E-02 | 6.7337E-01 | -4.8487E-01 | 1.7913E-01 | 2.8255E-01 | -1.567E+00 | 0 |
| 6 | 20 | -3.9979E-01 | 8.9943E-02 | 4.4677E-01 | -1.5839E+00 | 2.8836E+00 | 0 | 0 |
| 7 | -89.496 | -2.7674E-01 | 3.5663E-02 | 2.2566E-01 | -6.4965E-01 | 1.2484E+00 | -6.8854E-01 | -3.9396E-04 |
| 8 | -62.087 | 2.4986E-02 | -1.9786E-02 | -4.364E-02 | 2.2074E-02 | -1.0922E-03 | -4.7323E-04 | 0 |
| 9 | -8.6987 | -9.5913E-02 | 3.4374E-01 | -3.265E-01 | 1.5559E-01 | -4.2398E-02 | 6.3123E-03 | -2.5434E-05 |
| 10 | -8.7613 | -3.0705E-01 | 3.6024E-01 | -1.813E-01 | 5.0197E-02 | -7.993E-03 | 6.922E-04 | 0 |
| 11 | -11.174 | -1.8423E-01 | 1.4821E-01 | -7.4451E-02 | 2.2964E-02 | -4.2803E-03 | 4.38E-04 | -1.8651E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.63 | mm | 0.021 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.86 | mm | 0.0469 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -52.54 | mm | 0.42 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.13 | mm | 0.017 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.69 | mm | 0.0135 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
