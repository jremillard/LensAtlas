# Miniature camera lens, 5 elements, 2.83 mm, f/2.52

- lens: US8743479B2/embodiment-8
- source: US8743479B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.83
- f_number: 2.52
- half_field_deg: 37.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 2.83 mm at f/2.52, with a
half field of 37.8 degrees.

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
- Half field: 37.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.65304 | 0.396 | 1.544 / 55.9 | element 1, asphere |
| 2 | -6.7721 | -0.013 | air | asphere |
| 3 | infinity | 0.109 | air | stop |
| 4 | 4.5548 | 0.25 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.50153 | 0.161 | air | asphere |
| 6 | -17.5439 | 0.408 | 1.535 / 56.3 | element 3, asphere |
| 7 | -1.38318 | 0.261 | air | asphere |
| 8 | -0.77785 | 0.324 | 1.535 / 56.3 | element 4, asphere |
| 9 | -0.76723 | 0.272 | air | asphere |
| 10 | 3.3424 | 0.531 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.95476 | 0.45 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.249 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.0950675 | -2.36154E-02 | -1.95897E-01 | 5.32647E-01 | -9.02546E-01 | -4.63998E-01 | -2.98896E-01 | 0 |
| 2 | -1 | -1.56969E-01 | 5.16697E-01 | -1.63173E+00 | 7.07325E-01 | -8.93676E-01 | 3.27606E+00 | 0 |
| 4 | 3 | -4.41319E-01 | 1.2331E+00 | -3.17359E+00 | 2.19894E-01 | 4.61646E+00 | -2.79307E+00 | 0 |
| 5 | -11.8964 | -4.15652E-02 | 3.78758E-01 | -1.24774E+00 | 2.73781E-01 | -3.14558E-01 | 2.50121E+00 | 0 |
| 6 | -1 | -2.59277E-01 | 1.66107E-01 | 1.33968E+00 | -5.36153E-01 | -1.57154E+00 | 2.75117E+00 | -1.52324E+00 |
| 7 | 1.03421 | 1.39113E-03 | 4.80047E-02 | 2.14466E-01 | 1.36946E+00 | -3.98031E-01 | 1.63765E-01 | 0 |
| 8 | -2.45094 | 3.12296E-01 | -5.79806E-01 | 1.42047E+00 | -1.4177E+00 | 2.99715E-01 | 4.99523E-01 | -4.20386E-01 |
| 9 | -0.892107 | 6.10495E-01 | -3.9474E-01 | 1.44164E-01 | 2.27544E-01 | -1.22175E-01 | -1.38974E-01 | 7.05271E-02 |
| 10 | -20 | -2.50576E-01 | 1.095E-01 | -4.74917E-02 | 9.82261E-03 | 7.25932E-03 | -2.03142E-04 | -1.29984E-03 |
| 11 | -6.47853 | -1.29471E-01 | 6.28754E-02 | -2.737E-02 | 6.53944E-03 | -1.05267E-03 | 1.06963E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.83 | mm | 0.0113 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.48 | mm | 0.0198 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.62 | mm | 0.029 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.78 | mm | 0.0222 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 9.04 | mm | 0.0723 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.71 | mm | 0.0217 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
