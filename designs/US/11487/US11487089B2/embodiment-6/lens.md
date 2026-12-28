# Miniature camera lens, 5 elements, 3.04 mm, f/2.25

- lens: US11487089B2/embodiment-6
- source: US11487089B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.04
- f_number: 2.25
- half_field_deg: 43
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly including five lenses of +−++− or +−−+− refractive powers, imaging apparatus and electronic
device". It has 5 elements and 10 aspheric surfaces. The focal length is 3.04 mm at f/2.25, with a
half field of 43 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 400 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.233 | air | stop |
| 2 | 1.038 | 0.401 | 1.545 / 56.1 | element 1, asphere |
| 3 | 3.22 | 0.066 | air | asphere |
| 4 | 100 | 0.18 | 1.669 / 19.5 | element 2, asphere |
| 5 | 5.919 | 0.108 | air | asphere |
| 6 | infinity | 0.111 | air |  |
| 7 | 13.956 | 0.198 | 1.669 / 19.5 | element 3, asphere |
| 8 | 7.924 | 0.402 | air | asphere |
| 9 | -5.33 | 0.419 | 1.566 / 37.4 | element 4, asphere |
| 10 | -1.113 | 0.356 | air | asphere |
| 11 | -3.952 | 0.31 | 1.544 / 56 | element 5, asphere |
| 12 | 1.496 | 0.35 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.38 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -3.4133E-02 | 3.2639E-01 | -2.1061E+00 | 5.6042E+00 | -7.5878E+00 | 1.9698E+00 | 0 |
| 3 | 0 | -3.301E-01 | 8.5851E-01 | -5.8694E+00 | 2.7926E+01 | -6.0764E+01 | 4.5632E+01 | 0 |
| 4 | 0 | -3.1891E-01 | 1.9333E+00 | -6.6931E+00 | 2.8595E+01 | -6.2409E+01 | 4.9167E+01 | 0 |
| 5 | 0 | -9.9027E-02 | 8.4525E-01 | 4.6414E+00 | -2.8016E+01 | 7.4522E+01 | -7.7582E+01 | 0 |
| 7 | 0 | -6.7412E-01 | 1.5178E+00 | -2.1943E+01 | 1.829E+02 | -8.4647E+02 | 2.2029E+03 | -2.968E+03 |
| 8 | 0 | -3.831E-01 | -8.675E-01 | 7.1132E+00 | -3.1762E+01 | 9.3131E+01 | -1.7054E+02 | 1.908E+02 |
| 9 | 0 | 1.247E-01 | 4.3299E-02 | -1.0571E+00 | 2.5395E+00 | -3.3381E+00 | 2.5907E+00 | -1.16E+00 |
| 10 | -1 | 3.8884E-01 | -3.2087E-01 | 1.2908E-01 | 2.5515E-01 | -4.9571E-01 | 3.7752E-01 | -1.5067E-01 |
| 11 | 0 | 5.5751E-03 | -4.3924E-01 | 6.8833E-01 | -4.8606E-01 | 1.9633E-01 | -4.8203E-02 | 7.101E-03 |
| 12 | -1 | -3.9306E-01 | 2.8292E-01 | -1.8664E-01 | 1.0328E-01 | -4.3965E-02 | 1.3151E-02 | -2.5454E-03 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | 1.5633E+03 | 0 |
| 8 | -1.1843E+02 | 3.0367E+01 |
| 9 | 2.7677E-01 | -2.7309E-02 |
| 10 | 3.1201E-02 | -2.6468E-03 |
| 11 | -5.7302E-04 | 1.9155E-05 |
| 12 | 2.8287E-04 | -1.3569E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.04 | mm | 0.0122 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.64 | mm | 0.0211 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.41 | mm | 0.0753 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -27.77 | mm | 0.222 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.4 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.96 | mm | 0.0157 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
