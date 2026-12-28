# Wide-angle lens, 5 elements, 1.58 mm, f/2.35

- lens: US9417438B2/embodiment-3
- source: US9417438B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.58
- f_number: 2.35
- half_field_deg: 48
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens system, image
capturing device and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 1.58 mm at f/2.35, with a half field of 48 degrees.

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
- Half field: 48.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.462 | 0.277 | 1.544 / 55.9 | element 1, asphere |
| 2 | 33.301 | 0.394 | air | asphere |
| 3 | infinity | 0.052 | air | stop |
| 4 | -36.618 | 0.352 | 1.544 / 55.9 | element 2, asphere |
| 5 | -2.406 | 0.034 | air | asphere |
| 6 | 3.303 | 0.2 | 1.607 / 26.6 | element 3, asphere |
| 7 | 1.697 | 0.082 | air | asphere |
| 8 | -6.162 | 0.836 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.52 | 0.03 | air | asphere |
| 10 | 0.805 | 0.25 | 1.65 / 21.4 | element 5, asphere |
| 11 | 0.398 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.432 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -90 | 3.8309E-01 | -2.7933E-01 | 4.2121E-01 | -5.5448E-01 | 5.1758E-01 | 1.2208E-01 | 0 |
| 2 | -11.374 | 4.7248E-01 | 7.893E-01 | -8.1749E+00 | 3.0041E+01 | -5.2745E+01 | 4.1238E+01 | -3.9152E-01 |
| 4 | -90 | -1.557E-01 | -1.6023E+00 | 3.7347E+00 | -4.7874E+01 | 0 | 0 | 0 |
| 5 | -21.843 | -2.1609E+00 | 8.6007E+00 | -5.0131E+01 | 1.5592E+02 | -2.2602E+02 | 0 | 0 |
| 6 | 18.496 | -2.7054E+00 | 8.4324E+00 | -4.4357E+01 | 1.3269E+02 | -1.5898E+02 | 7.0505E+01 | -1.1254E+01 |
| 7 | -19.198 | -2.2924E-01 | -1.587E+00 | 9.8494E+00 | -3.141E+01 | 4.6718E+01 | -2.4655E+01 | 0 |
| 8 | 23.834 | 5.105E-01 | -1.8617E+00 | 7.5521E+00 | -2.1509E+01 | 3.0691E+01 | -1.6512E+01 | 0 |
| 9 | -1.8741 | 3.169E-01 | -2.7037E+00 | 7.6373E+00 | -1.2737E+01 | 1.2487E+01 | -5.0205E+00 | 2.8837E-02 |
| 10 | -9.7261 | 2.1926E-02 | -1.8322E+00 | 4.803E+00 | -6.6325E+00 | 4.9145E+00 | -1.8155E+00 | 2.6274E-01 |
| 11 | -3.5492 | -4.712E-01 | 4.5931E-01 | -2.7123E-01 | 4.98E-03 | 8.2979E-02 | -4.0457E-02 | 6.2742E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.58 | mm | 0.00632 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -728.42 | mm | 5.83 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.72 | mm | 0.0378 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.03 | mm | 0.0482 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 0.99 | mm | 0.00792 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.6 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
