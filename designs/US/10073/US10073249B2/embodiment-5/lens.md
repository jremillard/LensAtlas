# Miniature camera lens, 6 elements, 1.81 mm, f/1.95

- lens: US10073249B2/embodiment-5
- source: US10073249B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.81
- f_number: 1.95
- half_field_deg: 41.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 1.81 mm at f/1.95, with a half field of 41.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.274 | 0.216 | 1.544 / 55.9 | element 1, asphere |
| 2 | -1.271 | 0.05 | air | asphere |
| 3 | 1.038 | 0.311 | 1.544 / 55.9 | element 2, asphere |
| 4 | 1.358 | 0.05 | air | asphere |
| 5 | infinity | 0.07 | air | stop |
| 6 | 1.058 | 0.18 | 1.64 / 23.3 | element 3, asphere |
| 7 | 1.011 | 0.131 | air | asphere |
| 8 | 5.265 | 0.481 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.695 | 0.07 | air | asphere |
| 10 | -0.492 | 0.309 | 1.64 / 23.3 | element 5, asphere |
| 11 | -0.595 | 0.035 | air | asphere |
| 12 | 1.144 | 0.28 | 1.544 / 55.9 | element 6, asphere |
| 13 | 0.518 | 0.4 | air | asphere |
| 14 | infinity | 0.1 | 1.517 / 64.2 |  |
| 15 | infinity | 0.319 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -8.6219 | 3.8889E-02 | 1.8407E-02 | 6.0851E-02 | -1.876E-02 | 0 | 0 | 0 |
| 2 | -8.3896 | 1.8487E-02 | 1.04E-01 | -2.3913E-02 | 8.9207E-02 | 0 | 0 | 0 |
| 3 | -1.0179 | -2.1973E-01 | 7.5934E-01 | -4.9097E+00 | 1.4777E+01 | -1.7318E+01 | -1.4193E+00 | 0 |
| 4 | 0.30638 | -1.053E+00 | 4.8112E-01 | -2.5393E-01 | -5.0623E-01 | 2.9815E+00 | -1.0239E+01 | 0 |
| 6 | 0.72036 | -1.0918E+00 | -1.4842E+00 | -4.7024E+00 | 2.5291E+01 | -2.8001E+01 | -1.7379E+01 | 0 |
| 7 | -1.1247 | -3.9996E-01 | -2.0627E+00 | 1.8743E+00 | 1.2519E+01 | -4.5312E+01 | 3.5032E+01 | 0 |
| 8 | 20 | -8.6736E-02 | -6.5268E-01 | 4.4745E+00 | -9.7976E+00 | -2.7318E-01 | 3.9109E+01 | -4.4634E+01 |
| 9 | -1.1484 | 3.1551E-01 | -5.2083E-01 | 2.2735E+00 | -6.4721E+00 | 6.491E+00 | 1.3672E+01 | 0 |
| 10 | -3.0783 | 4.836E-01 | -1.6986E-01 | 3.3415E+00 | -1.9339E+01 | 3.952E+01 | -3.3541E+01 | 9.8343E+00 |
| 11 | -4.7674 | 8.9446E-02 | 1.8429E+00 | -5.1174E+00 | 8.7798E+00 | -8.6462E+00 | 3.514E+00 | -1.409E-01 |
| 12 | -0.44243 | -1.629E+00 | 3.9197E+00 | -7.9753E+00 | 1.0977E+01 | -8.9203E+00 | 3.8588E+00 | -6.8905E-01 |
| 13 | -5.6966 | -5.7132E-01 | 1.1617E+00 | -1.9172E+00 | 2.0254E+00 | -1.3215E+00 | 4.8769E-01 | -7.7288E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.81 | mm | 0.00724 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 37.46 | mm | 0.3 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.02 | mm | 0.0482 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 73.54 | mm | 0.588 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.16 | mm | 0.00928 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 26.8 | mm | 0.214 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.06 | mm | 0.0165 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful values** `f_element3` (calculated 71.9031), `f_element5` (calculated 26.0106): weak
  steep meniscus; the value lies within the spread that rounding of the printed radii, thickness and
  index allows.
