# Miniature camera lens, 3 elements, 2.62 mm, f/2.83

- lens: US7564635B1/embodiment-1
- source: US7564635B1
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.62
- f_number: 2.83
- half_field_deg: 32.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical lens system for
taking image". It has 3 elements and 6 aspheric surfaces. The focal length is 2.62 mm at f/2.83,
with a half field of 32.9 degrees.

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
- Half field: 32.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.097 | air | stop |
| 2 | 1.15742 | 0.324 | 1.544 / 55.9 | element 1, asphere |
| 3 | 3.4287 | 0.845 | air | asphere |
| 4 | -0.54216 | 0.3 | 1.544 / 55.9 | element 2, asphere |
| 5 | -0.63719 | 0.05 | air | asphere |
| 6 | 1.3683 | 0.625 | 1.544 / 55.9 | element 3, asphere |
| 7 | 1.45676 | 0.25 | air | asphere |
| 8 | infinity | 0.3 | 1.517 / 64.2 |  |
| 9 | infinity | 0.05 | air |  |
| 10 | infinity | 0.4 | 1.517 / 64.2 |  |
| 11 | infinity | 0.407 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.181882 | 8.60233E-02 | -1.50472E-02 | 4.7595E-01 | 0 | 0 |
| 3 | 36.0023 | 5.25618E-03 | -5.02195E-01 | 2.79215E+00 | -7.90842E+00 | 0 |
| 4 | -0.610384 | 4.00551E-01 | 4.7588E-01 | -1.4356E+00 | 8.16882E+00 | -8.56322E+00 |
| 5 | -0.924869 | -6.63351E-02 | 2.30581E-01 | 5.25284E-01 | 5.46476E-01 | -8.42492E-01 |
| 6 | -7.88241 | -1.03925E-01 | 9.66128E-02 | -4.34932E-02 | 1.44641E-03 | 1.80807E-03 |
| 7 | -6.45929 | -1.87211E-01 | 1.10788E-01 | -4.33451E-02 | 6.10503E-03 | -3.48397E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.62 | mm | 0.0105 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.06 | mm | 0.0245 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 59.4 | mm | 0.475 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.87 | mm | 0.095 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
- **Corrected misprint:** the aspheric term A8 of surface 4 is -1.4356E+00, not -4.4356E+00; one
  digit is wrong in the patent. Traced with TrueRay, the light spots from the middle to the edge of
  the field are now 2.6, 2.8, 2.9, 4.3 micrometers (rms radius); with the printed value they are
  2.6, 41, 81, 122. No other single wrong digit, sign or power of ten in the table does as well, and
  the printed focal lengths don't depend on this value.
