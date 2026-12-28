# Wide-angle lens, 3 elements, 0.89 mm, f/2.45

- lens: US8724239B2/embodiment-7
- source: US8724239B2
- example: Embodiment 7, TABLE-US-00019 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.89
- f_number: 2.45
- half_field_deg: 50.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd from the patent "Optical lens system for image
taking". It has 3 elements and 6 aspheric surfaces. The focal length is 0.89 mm at f/2.45, with a
half field of 50.9 degrees.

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
- Half field: 50.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -23.618328 | 0.256 | 1.514 / 56.8 | element 1, asphere |
| 2 | 0.847324 | 0.556 | air | asphere |
| 3 | infinity | -0.003 | air | stop |
| 4 | 1.008607 | 0.709 | 1.566 / 61.1 | element 2, asphere |
| 5 | -0.388975 | 0.05 | air | asphere |
| 6 | -5.706234 | 0.24 | 1.64 / 23.3 | element 3, asphere |
| 7 | 0.784887 | 0.4 | air | asphere |
| 8 | infinity | 0.2 | 1.517 / 64.2 |  |
| 9 | infinity | 0.289 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1 | 1.51059E+00 | -2.94343E+00 | 2.59719E+00 | -1.09962E+00 | 4.52549E-03 |
| 2 | -1.12327 | 2.85015E+00 | 1.12772E+01 | -8.7811E+01 | 2.22251E+02 | 0 |
| 4 | -62.3732 | 5.844E+00 | -1.12538E+02 | 1.21831E+03 | -6.50842E+03 | 0 |
| 5 | -0.836867 | 2.3603E+00 | -2.56736E+01 | 1.33461E+02 | -3.18978E+02 | 0 |
| 6 | -294.983 | -1.26038E+00 | -2.06275E+01 | 1.01029E+02 | -2.88252E+02 | -5.86459E+00 |
| 7 | -0.625489 | -3.15904E+00 | 6.41351E+00 | -1.29752E+01 | 1.35893E+01 | -2.78031E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.89 | mm | 0.006 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.59 | mm | 0.0127 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 0.61 | mm | 0.006 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -1.06 | mm | 0.00848 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
