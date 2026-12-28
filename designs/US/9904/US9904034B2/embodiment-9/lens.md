# Miniature camera lens, 4 elements, 2.38 mm, f/2.5

- lens: US9904034B2/embodiment-9
- source: US9904034B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.38
- f_number: 2.5
- half_field_deg: 43.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens system,
image capturing apparatus and electronic device". It has 4 elements and 8 aspheric surfaces. The
focal length is 2.38 mm at f/2.5, with a half field of 43.2 degrees.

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
- Half field: 43.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.136 | 0.281 | 1.535 / 55.8 | element 1, asphere |
| 2 | 3.307 | 0.04 | air | asphere |
| 3 | infinity | 0.356 | air | stop |
| 4 | -3.265 | 0.22 | 1.65 / 21.4 | element 2, asphere |
| 5 | -7.337 | 0.238 | air | asphere |
| 6 | -3.513 | 0.643 | 1.535 / 55.8 | element 3, asphere |
| 7 | -0.643 | 0.098 | air | asphere |
| 8 | 1.215 | 0.25 | 1.535 / 55.8 | element 4, asphere |
| 9 | 0.459 | 0.5 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 0.43 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.44683 | 5.9346E-02 | -9.0959E-02 | 6.1201E-01 | -1.8662E+00 | 0 | 0 | 0 |
| 2 | -90 | 2.5671E-01 | -9.4806E-01 | 1.3542E+00 | -2.0836E+00 | 0 | 0 | 0 |
| 4 | 12.089 | -4.0918E-01 | 5.5301E-01 | -4.5184E+00 | 1.2679E+01 | -1.2003E+01 | 0 | 0 |
| 5 | 88.323 | -2.9947E-01 | 8.5879E-01 | -2.8477E+00 | 5.5854E+00 | -4.64E+00 | 2.7746E+00 | 0 |
| 6 | 2.3938 | -3.9977E-02 | 2.8493E-01 | -3.7425E-01 | 1.743E-01 | 2.7187E-02 | -2.8E-02 | 0 |
| 7 | -1.4805 | 5.086E-01 | -1.1031E+00 | 1.2405E+00 | -3.4012E-01 | -3.3878E-01 | 2.4647E-01 | -4.4674E-02 |
| 8 | -40.503 | -1.0498E-01 | -1.0917E-01 | 1.8736E-01 | -1.0151E-01 | 2.7627E-02 | -3.8438E-03 | 2.1754E-04 |
| 9 | -4.5293 | -1.7033E-01 | 1.0577E-01 | -4.9875E-02 | 1.4756E-02 | -2.3491E-03 | 1.7736E-04 | -5.0149E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.38 | mm | 0.00952 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.09 | mm | 0.0247 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.25 | mm | 0.074 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.36 | mm | 0.0109 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.56 | mm | 0.0125 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
