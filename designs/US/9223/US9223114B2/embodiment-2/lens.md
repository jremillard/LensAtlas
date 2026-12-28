# Miniature camera lens, 5 elements, 2.33 mm, f/1.95

- lens: US9223114B2/embodiment-2
- source: US9223114B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.33
- f_number: 1.95
- half_field_deg: 43.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing lens
assembly, image capturing device and mobile terminal". It has 5 elements and 10 aspheric surfaces.
The focal length is 2.33 mm at f/1.95, with a half field of 43.9 degrees.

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
- Half field: 43.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.104 | air | stop |
| 2 | 1.395 | 0.307 | 1.565 / 56 | element 1, asphere |
| 3 | 2.15 | 0.157 | air | asphere |
| 4 | 4.389 | 0.329 | 1.565 / 56 | element 2, asphere |
| 5 | 9.672 | 0.05 | air | asphere |
| 6 | 2.309 | 0.246 | 1.65 / 21.4 | element 3, asphere |
| 7 | 3.497 | 0.355 | air | asphere |
| 8 | -1.124 | 0.541 | 1.565 / 56 | element 4, asphere |
| 9 | -0.604 | 0.03 | air | asphere |
| 10 | 2.238 | 0.499 | 1.65 / 21.4 | element 5, asphere |
| 11 | 0.717 | 0.5 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.289 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -4.2159 | -3.5348E-02 | 2.1374E+00 | -1.7216E+01 | 6.3492E+01 | -1.1854E+02 | 8.5298E+01 | 0 |
| 3 | -3.0932 | -2.0596E-01 | 2.5432E-01 | -5.7272E+00 | 1.7729E+01 | -3.251E+01 | 2.827E+01 | 0 |
| 4 | -50 | -1.0512E-01 | -1.1107E+00 | 2.9119E+00 | -1.8631E+01 | 4.8564E+01 | -3.492E+01 | 0 |
| 5 | -30 | -8.6753E-01 | -2.2685E+00 | 2.7387E+01 | -1.3962E+02 | 3.8856E+02 | -5.3039E+02 | 2.782E+02 |
| 6 | -20.113 | -8.3937E-01 | 6.6236E-01 | -3.5489E+00 | 1.4556E+01 | -1.5651E+01 | 8.2552E-01 | -1.3726E-01 |
| 7 | -9.3882 | -1.4576E-01 | -3.849E-01 | 1.7632E+00 | -3.4689E+00 | 4.6578E+00 | -3.8244E+00 | 1.2242E+00 |
| 8 | -0.96253 | 5.9688E-03 | -5.6575E-01 | 2.5774E+00 | -3.181E+00 | 1.4731E+00 | 3.1662E-01 | -4.8689E-01 |
| 9 | -1.7122 | 2.106E-01 | -1.3255E+00 | 2.9934E+00 | -4.1931E+00 | 4.3472E+00 | -2.5794E+00 | 6.0631E-01 |
| 10 | -0.3386 | -2.1018E-01 | 1.5092E-01 | -9.4103E-02 | 3.8191E-02 | -9.688E-03 | 1.5363E-03 | -1.4966E-04 |
| 11 | -6.0932 | -8.083E-02 | 4.4891E-02 | -1.8409E-02 | 3.6363E-03 | -1.0283E-04 | -7.7326E-05 | 8.305E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.33 | mm | 0.00932 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.13 | mm | 0.049 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 13.91 | mm | 0.111 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.67 | mm | 0.0774 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.68 | mm | 0.0134 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.87 | mm | 0.015 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
