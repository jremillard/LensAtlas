# Miniature camera lens, 5 elements, 2.8 mm, f/2.25

- lens: US9097877B2/embodiment-3
- source: US9097877B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.8
- f_number: 2.25
- half_field_deg: 41.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image lens assembly and image
capturing device". It has 5 elements and 10 aspheric surfaces. The focal length is 2.8 mm at f/2.25,
with a half field of 41.6 degrees.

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
- Half field: 41.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.667 | 0.322 | 1.544 / 55.9 | element 1, asphere |
| 2 | 4.779 | 0.012 | air | asphere |
| 3 | infinity | 0.193 | air | stop |
| 4 | 3.009 | 0.547 | 1.544 / 55.9 | element 2, asphere |
| 5 | -21.379 | 0.299 | air | asphere |
| 6 | -1.466 | 0.62 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.971 | 0.04 | air | asphere |
| 8 | -9.007 | 0.25 | 1.64 / 23.3 | element 4, asphere |
| 9 | 7.851 | 0.05 | air | asphere |
| 10 | 1.118 | 0.45 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.905 | 0.7 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.526 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.007 | -6.6728E-02 | -1.0819E-01 | 2.2883E-01 | -4.8883E-02 | -3.2977E+00 | 7.318E+00 | -5.3229E+00 |
| 2 | 1 | -2.4405E-01 | -1.2064E-01 | -6.0253E-02 | -4.7125E-01 | 8.2626E-01 | -9.4922E-01 | 1.1871E+00 |
| 4 | -0.34725 | -2.4018E-01 | -4.6514E-01 | 5.7935E-01 | -1.6294E+00 | -1.455E+00 | 2.2518E+00 | 2.0205E+00 |
| 5 | -30 | -7.0324E-02 | -3.6632E-01 | 1.5624E-03 | 4.3265E-02 | 5.0513E-02 | -1.0839E-01 | 1.9135E-01 |
| 6 | -8.9848 | -6.6362E-02 | -7.4835E-02 | -2.0564E-01 | 1.2901E-01 | 1.7518E-01 | 1.6291E-01 | -1.8267E-01 |
| 7 | -0.61951 | -1.7693E-01 | 1.8397E-01 | -3.0443E-02 | -2.7022E-02 | -9.9556E-03 | -4.0313E-04 | 4.0931E-02 |
| 8 | -1 | -5.5206E-01 | -5.4258E-02 | 1.9433E-01 | 9.6628E-02 | -2.7304E-03 | -2.6847E-02 | -1.1666E-02 |
| 9 | -7.3002 | -3.9746E-01 | 1.0931E-01 | 7.0337E-03 | 3.0605E-02 | 9.7079E-03 | -5.4642E-03 | -2.9376E-03 |
| 10 | -7.5388 | -5.7864E-03 | -1.3181E-01 | 9.0925E-02 | -2.7113E-02 | 3.0628E-03 | 0 | 0 |
| 11 | -4.1235 | -5.6962E-02 | -7.1836E-03 | 6.6571E-03 | -1.6761E-03 | 1.1117E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.8 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 10.52 | mm | 0.0842 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.89 | mm | 0.0391 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.67 | mm | 0.0294 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.52 | mm | 0.0522 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -33.7 | mm | 0.27 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element5` (calculated -34.1576): weak 5th element (printed -33.70, calc
  -34.16), table rounding.
