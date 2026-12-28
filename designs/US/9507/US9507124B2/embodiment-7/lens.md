# Wide-angle lens, 4 elements, 1.39 mm, f/2.65

- lens: US9507124B2/embodiment-7
- source: US9507124B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.39
- f_number: 2.65
- half_field_deg: 52.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing lens
assembly, imaging unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 1.39 mm at f/2.65, with a half field of 52.5 degrees.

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
- Half field: 52.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.853 | 0.3 | 1.634 / 23.8 | element 1, asphere |
| 2 | 0.778 | 0.901 | air | asphere |
| 3 | infinity | 0.108 | air | stop |
| 4 | 14.162 | 0.839 | 1.544 / 55.9 | element 2, asphere |
| 5 | -0.926 | 0.07 | air | asphere |
| 6 | 3.541 | 0.786 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.517 | 0.04 | air | asphere |
| 8 | -0.535 | 0.288 | 1.634 / 23.8 | element 4, asphere |
| 9 | 111.111 | 0.5 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.597 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.28491 | 7.3867E-01 | -1.1827E+00 | 1.7394E+00 | -1.6373E+00 | 5.469E-01 | 0 | 0 |
| 2 | -3.5515 | 2.2686E+00 | -5.992E-01 | -7.6155E+00 | 3.8873E+01 | -5.3419E+01 | 0 | 0 |
| 4 | -73.234 | -1.7228E-01 | -9.9089E-01 | 1.3425E+01 | -1.2275E+02 | 4.1614E+02 | -4.3296E+02 | 0 |
| 5 | -0.029609 | 2.0033E-01 | -8.8009E-01 | 1.5428E+00 | -1.5927E+00 | 2.1844E-01 | 3.4862E-01 | 0 |
| 6 | -3.3332 | 1.6052E-01 | -8.4492E-01 | 2.4024E+00 | -5.3668E+00 | 5.7301E+00 | -2.1166E+00 | 0 |
| 7 | -3.3702 | 1.2311E-01 | -1.3219E+00 | 4.8706E+00 | -9.4193E+00 | 8.5203E+00 | -2.7152E+00 | 0 |
| 8 | -2.7696 | 1.1311E+00 | -6.9197E+00 | 2.1703E+01 | -3.9623E+01 | 4.2055E+01 | -2.3515E+01 | 5.3032E+00 |
| 9 | -2.5236 | 7.5668E-01 | -2.7181E+00 | 5.7313E+00 | -7.1923E+00 | 5.2847E+00 | -2.0792E+00 | 3.326E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.39 | mm | 0.006 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.37 | mm | 0.019 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.63 | mm | 0.013 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.89 | mm | 0.00712 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -0.84 | mm | 0.00672 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
