# Miniature camera lens, 4 elements, 2.34 mm, f/1.43

- lens: US11662551B2/embodiment-12
- source: US11662551B2
- example: Embodiment 12, TABLE-US-00033 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.34
- f_number: 1.43
- half_field_deg: 39.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens assembly, image
capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length
is 2.34 mm at f/1.43, with a half field of 39.1 degrees.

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
- Half field: 39.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.084 | air | stop |
| 2 | 2.694 | 0.956 | 1.639 / 23.5 | element 1, asphere |
| 3 | 8.93 | -0.069 | air | asphere |
| 4 | infinity | 0.305 | air |  |
| 5 | 1.483 | 0.299 | 1.639 / 23.5 | element 2, asphere |
| 6 | 1.974 | 0.367 | air | asphere |
| 7 | -1.205 | 0.531 | 1.639 / 23.5 | element 3, asphere |
| 8 | -1.074 | 0.025 | air | asphere |
| 9 | 0.981 | 0.479 | 1.639 / 23.5 | element 4, asphere |
| 10 | 0.814 | 0.7 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.2 |  |
| 12 | infinity | 0.174 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -90 | 4.9954E-01 | -2.4496E+00 | 9.2981E+00 | -2.4095E+01 | 3.8024E+01 | -3.2692E+01 | 1.1675E+01 |
| 3 | 0 | -2.4225E-01 | -1.6115E-01 | 9.9775E-01 | -2.4531E+00 | 3.3328E+00 | -2.3311E+00 | 6.6337E-01 |
| 5 | 0 | -2.4083E-01 | -2.5721E-01 | -1.2573E+00 | 5.4059E+00 | -1.6311E+01 | 3.0885E+01 | -3.1588E+01 |
| 6 | 0 | 1.8888E-01 | -8.4217E-01 | 1.1428E+00 | -2.1601E+00 | 4.117E+00 | -4.6313E+00 | 2.7257E+00 |
| 7 | -1.9618 | 5.0961E-01 | -1.4618E+00 | 3.4624E+00 | -4.2105E+00 | 1.6314E+00 | 2.0773E+00 | -3.1191E+00 |
| 8 | -1 | -1.7437E-01 | 5.8118E-01 | -1.3322E+00 | 2.4488E+00 | -3.5787E+00 | 3.8429E+00 | -2.5947E+00 |
| 9 | -1.1286 | -6.3617E-01 | 8.6517E-01 | -1.1973E+00 | 1.2556E+00 | -9.0551E-01 | 4.2681E-01 | -1.2427E-01 |
| 10 | -1 | -6.3431E-01 | 6.2532E-01 | -5.5813E-01 | 3.8112E-01 | -1.8641E-01 | 6.1787E-02 | -1.3023E-02 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 5 | 1.6195E+01 | -3.2859E+00 |
| 6 | -7.7751E-01 | 8.3794E-02 |
| 7 | 1.6064E+00 | -3.0129E-01 |
| 8 | 9.6193E-01 | -1.4892E-01 |
| 9 | 2.0213E-02 | -1.4039E-03 |
| 10 | 1.5658E-03 | -8.1471E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.34 | mm | 0.00936 | printed | TABLE-US-00033 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.7 | mm | 0.051 | printed | TABLE-US-00033 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 7.55 | mm | 0.0604 | printed | TABLE-US-00033 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.99 | mm | 0.0479 | printed | TABLE-US-00033 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 64.88 | mm | 0.519 | printed | TABLE-US-00033 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  conic constants.
- **Doubtful value** `f_element4` (calculated 63.2784): 64.88 vs 63.28; very weak lens, sensitive to
  rounding of the printed radii and index.
