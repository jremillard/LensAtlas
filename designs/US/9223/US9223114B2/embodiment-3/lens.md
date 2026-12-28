# Wide-angle lens, 5 elements, 2.24 mm, f/2

- lens: US9223114B2/embodiment-3
- source: US9223114B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.24
- f_number: 2
- half_field_deg: 46
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing lens
assembly, image capturing device and mobile terminal". It has 5 elements and 10 aspheric surfaces.
The focal length is 2.24 mm at f/2, with a half field of 46 degrees.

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
- Half field: 46.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.087 | air | stop |
| 2 | 1.321 | 0.2 | 1.634 / 23.8 | element 1, asphere |
| 3 | 1.068 | 0.059 | air | asphere |
| 4 | 1.633 | 0.458 | 1.544 / 55.9 | element 2, asphere |
| 5 | -16.156 | 0.073 | air | asphere |
| 6 | 2.545 | 0.242 | 1.634 / 23.8 | element 3, asphere |
| 7 | 2.866 | 0.309 | air | asphere |
| 8 | -1.109 | 0.551 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.605 | 0.03 | air | asphere |
| 10 | 1.563 | 0.433 | 1.634 / 23.8 | element 5, asphere |
| 11 | 0.668 | 0.5 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -4.6363 | -1.264E-01 | 1.7724E+00 | -1.5884E+01 | 6.5505E+01 | -1.345E+02 | 1.0646E+02 | 0 |
| 3 | -3.0313 | -1.9354E-01 | 5.7402E-01 | -5.2979E+00 | 1.7251E+01 | -3.45E+01 | 3.3121E+01 | 0 |
| 4 | -9.3484 | 6.5019E-02 | -6.4875E-01 | 3.0692E+00 | -1.8048E+01 | 4.7554E+01 | -3.8037E+01 | 0 |
| 5 | -1 | -7.8642E-01 | -1.8498E+00 | 2.738E+01 | -1.4026E+02 | 3.8816E+02 | -5.2947E+02 | 2.7979E+02 |
| 6 | -24.36 | -8.5403E-01 | 7.0473E-01 | -3.4275E+00 | 1.4626E+01 | -1.5789E+01 | 4.6959E-01 | 1.833E+00 |
| 7 | -9.5284 | -1.5992E-01 | -3.6516E-01 | 1.8321E+00 | -3.432E+00 | 4.6443E+00 | -3.8526E+00 | 1.1591E+00 |
| 8 | -1.6909 | 6.9984E-02 | -5.2422E-01 | 2.55E+00 | -3.2255E+00 | 1.4508E+00 | 3.2858E-01 | -4.4618E-01 |
| 9 | -1.6634 | 2.2081E-01 | -1.3391E+00 | 2.9991E+00 | -4.1581E+00 | 4.3751E+00 | -2.5737E+00 | 5.7891E-01 |
| 10 | -1.4574 | -2.825E-01 | 2.0098E-01 | -1.0425E-01 | 3.4983E-02 | -8.6239E-03 | 2.0607E-03 | -3.5258E-04 |
| 11 | -5.0308 | -9.9311E-02 | 5.3256E-02 | -2.1846E-02 | 4.393E-03 | -8.2704E-05 | -1.2577E-04 | 1.4203E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.24 | mm | 0.00896 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -12.66 | mm | 0.101 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.75 | mm | 0.022 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 27.73 | mm | 0.222 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.77 | mm | 0.0142 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.26 | mm | 0.0181 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
