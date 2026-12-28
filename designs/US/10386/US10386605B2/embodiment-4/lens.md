# Camera lens, 5 elements, 10 mm, f/2.8

- lens: US10386605B2/embodiment-4
- source: US10386605B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 2.8
- half_field_deg: 14.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing assembly, image
capturing apparatus, and electronic device comprising five-lens system having inflection point". It
has 5 elements and 10 aspheric surfaces. The focal length is 10 mm at f/2.8, with a half field of
14.1 degrees.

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
- Half field: 14.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.413 | air | stop |
| 2 | 3.202 | 1.676 | 1.544 / 55.9 | element 1, asphere |
| 3 | -5.549 | 0.222 | air | asphere |
| 4 | -1.975 | 0.832 | 1.639 / 23.5 | element 2, asphere |
| 5 | -7.515 | 0.148 | air | asphere |
| 6 | 10.73 | 0.915 | 1.66 / 20.4 | element 3, asphere |
| 7 | -2.561 | 0.1 | air | asphere |
| 8 | -6.71 | 0.5 | 1.639 / 23.5 | element 4, asphere |
| 9 | 2.508 | 0.555 | air | asphere |
| 10 | 4.237 | 0.561 | 1.544 / 55.9 | element 5, asphere |
| 11 | 5.453 | 0.5 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 4.233 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.75216 | -5.6388E-04 | -8.7061E-04 | -4.1063E-05 | 1.7746E-05 | -1.6361E-05 | 0 |
| 3 | -1.5318 | 3.5825E-02 | -2.3164E-02 | 6.8588E-03 | -1.4079E-03 | 1.5797E-04 | 0 |
| 4 | -7.7246 | 5.541E-02 | -3.8295E-02 | 1.353E-02 | -2.8451E-03 | 3.1215E-04 | 0 |
| 5 | -99 | 9.2546E-02 | -2.3575E-02 | -2.028E-02 | 1.2971E-02 | -2.975E-03 | 3.2115E-04 |
| 6 | 27.03 | -1.8601E-02 | 3.2093E-02 | -2.6895E-02 | 3.2294E-03 | 1.9362E-03 | -3.7463E-04 |
| 7 | -3.5899 | 2.5917E-02 | 5.8681E-03 | -2.0723E-02 | 1.0425E-02 | -2.233E-03 | 2.0654E-04 |
| 8 | -5.1682 | 6.7838E-02 | -4.9099E-02 | 1.225E-02 | -1.3325E-03 | 1.5795E-04 | 0 |
| 9 | -1.5545 | -4.6324E-02 | -6.0584E-03 | 1.2653E-02 | -7.1867E-03 | 1.7733E-03 | -4.0985E-06 |
| 10 | -19.541 | -5.1589E-02 | -1.1974E-02 | 7.5396E-03 | -3.5774E-03 | 9.0815E-04 | 0 |
| 11 | 4.3337 | -6.2643E-02 | 4.3553E-03 | -7.8621E-04 | 4.4819E-04 | -8.8343E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.45 | mm | 0.0356 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.22 | mm | 0.0258 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.8 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 30.07 | mm | 0.241 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
