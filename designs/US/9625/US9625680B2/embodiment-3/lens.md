# Miniature camera lens, 5 elements, 2.88 mm, f/2.25

- lens: US9625680B2/embodiment-3
- source: US9625680B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.88
- f_number: 2.25
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing lens
assembly, image capturing apparatus and electronic device". It has 5 elements and 10 aspheric
surfaces. The focal length is 2.88 mm at f/2.25, with a half field of 38 degrees.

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
- Half field: 38.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.201 | 0.24 | 1.53 / 55.8 | element 1, asphere |
| 2 | 1.342 | 0.15 | air | asphere |
| 3 | infinity | -0.054 | air | stop |
| 4 | 2.306 | 0.462 | 1.544 / 55.9 | element 2, asphere |
| 5 | -1.6 | 0.03 | air | asphere |
| 6 | 17.328 | 0.24 | 1.639 / 23.5 | element 3, asphere |
| 7 | 1.844 | 0.449 | air | asphere |
| 8 | -1.081 | 0.4 | 1.639 / 23.5 | element 4, asphere |
| 9 | -1.379 | 0.03 | air | asphere |
| 10 | 1.502 | 0.759 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.315 | 0.4 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.352 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.5931 | 2.4356E-02 | 7.7468E-02 | -1.4238E+00 | 1.967E+00 | -1.9555E+00 | 0 | 0 |
| 2 | -3.1893 | 8.3715E-03 | -3.8261E-02 | -1.1011E+00 | 7.6918E-01 | -5.8373E-01 | 0 | 0 |
| 4 | -25.532 | 1.7228E-01 | -2.118E-01 | -1.1853E-01 | 5.1099E-01 | 4.8181E-01 | -8.9488E-01 | 0 |
| 5 | -5.0474 | 4.3431E-01 | -5.5181E+00 | 3.04E+01 | -1.0474E+02 | 2.2714E+02 | -2.7473E+02 | 1.3848E+02 |
| 6 | -90 | 4.0162E-01 | -4.5272E+00 | 1.9235E+01 | -4.7427E+01 | 6.6729E+01 | -4.214E+01 | 0 |
| 7 | -7.0093 | 1.4677E-01 | -1.0666E+00 | 2.6429E+00 | -4.4116E+00 | 4.971E+00 | -3.3978E+00 | 0 |
| 8 | -12.51 | -3.7874E-01 | 2.006E+00 | -9.7401E+00 | 2.5897E+01 | -3.9505E+01 | 2.6227E+01 | -3.8682E+00 |
| 9 | -6.4835 | -4.0073E-02 | -2.0427E-01 | -5.3783E-01 | 3.7583E+00 | -7.0984E+00 | 5.5516E+00 | -1.514E+00 |
| 10 | -11.008 | -4.0778E-02 | -6.5872E-01 | 1.4767E+00 | -1.582E+00 | 8.9912E-01 | -2.5894E-01 | 2.9848E-02 |
| 11 | -3.7894 | -1.6749E-01 | 5.9897E-02 | 5.5375E-03 | -1.8117E-02 | 7.4703E-03 | -1.3327E-03 | 8.9883E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.88 | mm | 0.0115 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 13.55 | mm | 0.108 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.81 | mm | 0.0145 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.25 | mm | 0.026 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -16.42 | mm | 0.131 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 45.31 | mm | 0.362 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
