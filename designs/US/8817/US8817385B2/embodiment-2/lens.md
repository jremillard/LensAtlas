# Miniature camera lens, 5 elements, 3.47 mm, f/2.4

- lens: US8817385B2/embodiment-2
- source: US8817385B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.47
- f_number: 2.4
- half_field_deg: 32.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.47 mm at f/2.4, with a
half field of 32.4 degrees.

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
- Half field: 32.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.391 | 0.508 | 1.544 / 55.9 | element 1, asphere |
| 2 | 7.954 | 0.054 | air | asphere |
| 3 | infinity | 0.137 | air | stop |
| 4 | 4.737 | 0.281 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.806 | 0.194 | air | asphere |
| 6 | 10.327 | 0.645 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.935 | 0.1 | air | asphere |
| 8 | -0.71 | 0.26 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.057 | 0.283 | air | asphere |
| 10 | -3.861 | 0.839 | 1.535 / 56.3 | element 5, asphere |
| 11 | 2.366 | 0.4 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.299 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.7327 | -4.5182E-02 | 1.6646E-01 | -6.4062E-01 | 1.2895E+00 | -1.2323E+00 | 4.3612E-01 | 0 |
| 2 | -21.749 | -7.9929E-02 | 1.3697E-01 | 1.4322E-01 | -3.1997E-01 | -6.0167E-01 | 1.0544E+00 | 0 |
| 4 | -1 | -4.0665E-01 | 5.4112E-01 | -6.4631E-01 | 6.1596E-01 | -1.3258E+00 | 6.8644E-01 | 0 |
| 5 | -3.7331 | -2.9371E-01 | 6.3047E-01 | -4.978E-01 | -5.4828E-02 | 2.7868E-01 | -1.002E-01 | 0 |
| 6 | 3 | -1.1916E-01 | 5.0584E-02 | 4.8359E-01 | -3.2792E-01 | -1.5689E+00 | 3.0315E+00 | -1.6482E+00 |
| 7 | -0.11358 | 4.7597E-01 | -2.8099E-02 | -7.2415E-02 | 1.4124E-01 | -5.6696E-01 | 1.446E-01 | 3.4678E-01 |
| 8 | -2.219 | 5.4011E-01 | -5.8427E-01 | 6.4183E-01 | -8.6029E-01 | 2.4896E-01 | 2.8557E-01 | -3.3587E-01 |
| 9 | -1.203 | 3.4665E-01 | -3.534E-01 | 1.8021E-01 | 5.8915E-02 | -9.9669E-02 | -5.9602E-02 | 5.0325E-02 |
| 10 | -1.3384 | -3.3107E-01 | 1.0374E-01 | -6.4843E-02 | -5.9825E-02 | 4.4344E-02 | -4.3851E-03 | -5.0551E-04 |
| 11 | -13.017 | -1.1494E-01 | 5.2351E-02 | -2.4907E-02 | 6.5572E-03 | -9.1147E-04 | 2.8871E-05 | 9.1597E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.47 | mm | 0.0139 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.02 | mm | 0.0242 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.74 | mm | 0.0379 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.61 | mm | 0.0129 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.78 | mm | 0.0382 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.62 | mm | 0.021 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
