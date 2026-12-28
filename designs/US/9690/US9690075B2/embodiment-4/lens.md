# Wide-angle lens, 6 elements, 3.293 mm, f/2.4

- lens: US9690075B2/embodiment-4
- source: US9690075B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.293
- f_number: 2.4
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical image
capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.293 mm at
f/2.4, with a half field of 50 degrees.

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
- Half field: 50 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.00684 | air | stop |
| 2 | 3.97578 | 0.483259 | 1.565 / 58 | element 1, asphere |
| 3 | -11.5295 | 0.344813 | air | asphere |
| 4 | -1.42731 | 0.23 | 1.65 / 21.4 | element 2, asphere |
| 5 | -2.3358 | 0.05 | air | asphere |
| 6 | 3.02225 | 0.628311 | 1.565 / 58 | element 3, asphere |
| 7 | -16.0061 | 0.05 | air | asphere |
| 8 | 25.50234 | 0.326887 | 1.565 / 58 | element 4, asphere |
| 9 | 46.1488 | 0.566853 | air | asphere |
| 10 | 38.69807 | 0.5829 | 1.607 / 26.6 | element 5, asphere |
| 11 | -1.58063 | 0.473791 | air | asphere |
| 12 | -1.76233 | 0.402823 | 1.65 / 21.4 | element 6, asphere |
| 13 | 3.23819 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.116018 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 4.055623 | -5.377E-02 | -1.35996E-02 | -3.62743E-02 | -1.88346E-02 | 0 | 0 |
| 3 | 28.821253 | -7.34739E-02 | -8.79962E-02 | 5.61642E-02 | -8.63993E-02 | 0 | 0 |
| 4 | 0.486642 | 1.87624E-01 | -2.79912E-01 | 2.86997E-01 | -1.69451E-01 | 0 | 0 |
| 5 | -3.085723 | 3.34216E-02 | -6.6814E-02 | 4.73396E-02 | -2.6055E-02 | 0 | 0 |
| 6 | -31.51925 | 3.90152E-04 | -1.77561E-02 | 1.06212E-03 | -3.8182E-03 | 0 | 0 |
| 7 | 48.960235 | -4.68979E-02 | -3.1899E-03 | 5.24508E-05 | -2.04625E-03 | 0 | 0 |
| 8 | -25.911874 | 2.1815E-03 | 1.55065E-03 | 6.7479E-04 | -2.6029E-04 | 0 | 0 |
| 9 | -50 | 5.13773E-03 | 1.88969E-03 | 4.27282E-04 | -8.95322E-04 | 0 | 0 |
| 10 | -50 | -7.14985E-02 | 1.22018E-02 | -7.84665E-04 | -2.40109E-04 | -1.76769E-05 | -4.16118E-05 |
| 11 | -0.767309 | 1.7714E-02 | 8.80222E-04 | 1.03814E-03 | 1.40165E-04 | -8.77338E-06 | -2.16103E-05 |
| 12 | -0.008001 | 3.69278E-02 | 1.00995E-02 | -1.01854E-02 | 1.83712E-03 | 3.65006E-04 | -8.98571E-05 |
| 13 | -10.337418 | -1.60135E-02 | 6.56862E-04 | -2.05268E-05 | -2.72275E-06 | -1.51322E-07 | -1.92028E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.29344 | mm | 0.0132 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.2755 | mm | 0.0422 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.22255 | mm | 0.0498 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.53961 | mm | 0.0363 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 100 | mm | 0.8 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.49871 | mm | 0.02 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.68735 | mm | 0.0135 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 50 deg | 3.913 | mm | 0.0783 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, aspheric terms.
- **Doubtful value** `f_element6` (calculated -1.70174): patent's element focal lengths are for its
  555 nm reference wavelength, indices are d-line.
