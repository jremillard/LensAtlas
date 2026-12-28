# Miniature camera lens, 5 elements, 2.76 mm, f/2.52

- lens: US8743479B2/embodiment-7
- source: US8743479B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.76
- f_number: 2.52
- half_field_deg: 37.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 2.76 mm at f/2.52, with a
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
| 1 | 1.72357 | 0.379 | 1.544 / 55.9 | element 1, asphere |
| 2 | -7.8125 | -0.017 | air | asphere |
| 3 | infinity | 0.147 | air | stop |
| 4 | 5.2999 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.58265 | 0.157 | air | asphere |
| 6 | -100 | 0.375 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.33848 | 0.245 | air | asphere |
| 8 | -0.63587 | 0.275 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.66448 | 0.295 | air | asphere |
| 10 | 1.72414 | 0.405 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.78032 | 0.5 | air | asphere |
| 12 | infinity | 0.15 | 1.517 / 64.2 |  |
| 13 | infinity | 0.348 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.207214 | -2.04377E-02 | -3.47507E-01 | 7.97644E-01 | -1.07089E+00 | -1.24967E+00 | 8.55354E-02 | 0 |
| 2 | -1 | -1.9992E-01 | 2.15283E-01 | -9.1755E-01 | 4.64852E-01 | -3.72653E-01 | -1.22678E-01 | 0 |
| 4 | -10.5787 | -5.47173E-01 | 9.68458E-01 | -2.11538E+00 | 4.80822E-01 | 1.38045E-02 | 7.8492E-02 | 0 |
| 5 | -13.4923 | -1.53771E-01 | 3.32675E-01 | -9.42427E-01 | -1.93871E-01 | 5.23414E-02 | -4.25562E-02 | 0 |
| 6 | -1 | -2.54038E-01 | 1.9133E-01 | 1.10843E+00 | -6.2298E-01 | -1.72301E+00 | 2.95975E+00 | -1.81801E+00 |
| 7 | 1.11071 | 7.30263E-03 | 7.00038E-02 | 3.01046E-01 | 1.4483E+00 | -3.88056E-01 | 1.26691E-01 | 0 |
| 8 | -2.19413 | 2.83419E-01 | -5.27284E-01 | 1.47985E+00 | -1.4489E+00 | 2.272E-01 | 4.14911E-01 | -3.81991E-01 |
| 9 | -0.961997 | 6.57009E-01 | -3.93664E-01 | 1.35337E-01 | 2.41219E-01 | -1.02196E-01 | -1.50636E-01 | 3.89541E-02 |
| 10 | -18.6983 | -2.57238E-01 | 9.73731E-02 | -5.04063E-02 | 1.16528E-02 | 8.7503E-03 | 3.79956E-04 | -1.66161E-03 |
| 11 | -6.08172 | -1.65239E-01 | 7.60823E-02 | -3.18367E-02 | 6.52849E-03 | -8.13336E-04 | 1.11721E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.76 | mm | 0.011 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.63 | mm | 0.021 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.62 | mm | 0.029 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.49 | mm | 0.0199 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 11.4 | mm | 0.0912 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.09 | mm | 0.0247 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
