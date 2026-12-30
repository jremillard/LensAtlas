# Wide-angle lens, 6 elements, 1 mm, f/2.15

- lens: US9791670B2/embodiment-1
- source: US9791670B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.15
- half_field_deg: 63.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens, image capturing
device and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length is 1 mm
at f/2.15, with a half field of 63.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 63.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.018 | 0.255 | 1.544 / 55.9 | element 1, asphere |
| 2 | 0.553 | 0.425 | air | asphere |
| 3 | 0.995 | 0.3 | 1.633 / 23.4 | element 2, asphere |
| 4 | 0.84 | 0.256 | air | asphere |
| 5 | infinity | -0.026 | air | stop |
| 6 | 2.263 | 0.472 | 1.514 / 56.8 | element 3, asphere |
| 7 | -1.188 | 0.104 | air | asphere |
| 8 | 2.44 | 0.64 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.623 | 0.095 | air | asphere |
| 10 | -0.645 | 0.255 | 1.633 / 23.4 | element 5, asphere |
| 11 | 1.166 | 0.082 | air | asphere |
| 12 | 0.564 | 0.636 | 1.544 / 55.9 | element 6, asphere |
| 13 | 83.034 | 0.4 | air | asphere |
| 14 | infinity | 0.11 | 1.517 / 64.2 |  |
| 15 | infinity | 0.205 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.049227 | 3.1658E-01 | -8.1019E-01 | 7.8938E-01 | -3.5874E-01 | 6.3971E-02 | 0 | 0 |
| 2 | -0.73854 | 4.467E-01 | -2.2742E-01 | -1.1679E+01 | 2.8169E+01 | -1.8875E+01 | 0 | 0 |
| 3 | 0.24401 | -1.1812E-02 | 1.2351E+00 | -1.6029E+01 | 5.9385E+01 | -7.2674E+01 | 0 | 0 |
| 4 | -2.6108 | 1.5348E+00 | 4.4101E+00 | -4.4695E+01 | 4.702E+02 | -9.6417E+02 | 0 | 0 |
| 6 | 8.8144 | 2.4989E-02 | -5.5532E-01 | 6.8535E+00 | -1.9666E+01 | 0 | 0 | 0 |
| 7 | -3.0299 | -1.263E+00 | 2.0216E+00 | -1.0459E+01 | 2.0715E+01 | 0 | 0 | 0 |
| 8 | 0.39565 | -5.359E-01 | 7.9918E-01 | -1.4788E+00 | -3.2925E+00 | 0 | 0 | 0 |
| 9 | -0.89787 | 2.7958E+00 | -1.6443E+01 | 4.8331E+01 | -7.5388E+01 | 4.7744E+01 | 0 | 0 |
| 10 | -0.84168 | 3.7728E+00 | -2.4033E+01 | 7.6076E+01 | -1.5158E+02 | 1.7735E+02 | -8.7128E+01 | 0 |
| 11 | -36.612 | -8.3013E-02 | -3.6156E-01 | 7.2435E-01 | -6.6294E-01 | 3.9845E-01 | -1.1724E-01 | 0 |
| 12 | -6.5044 | -7.6512E-02 | 2.911E-01 | -7.4546E-01 | 7.8278E-01 | -3.8651E-01 | 7.3004E-02 | 0 |
| 13 | 30.359 | 3.6772E-01 | -4.8043E-01 | 2.2581E-01 | -4.5073E-02 | 2.1856E-02 | -1.602E-02 | 3.3656E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.49 | mm | 0.0119 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -33.5 | mm | 0.268 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.59 | mm | 0.0127 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 0.98 | mm | 0.00784 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -0.62 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 1.04 | mm | 0.00832 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table in the patent text leaves out its empty cells. The terms A16 of surfaces 11, 13 are
  placed where the picture is sharp over the whole field.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element2` (calculated -34.1087): weak meniscus (R 0.995/0.840); table gives
  -34.11, printed -33.50, within radius rounding.
