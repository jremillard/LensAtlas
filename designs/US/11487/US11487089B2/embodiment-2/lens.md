# Miniature camera lens, 5 elements, 3.6 mm, f/2.3

- lens: US11487089B2/embodiment-2
- source: US11487089B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.6
- f_number: 2.3
- half_field_deg: 41.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly including five lenses of +−++− or +−−+− refractive powers, imaging apparatus and electronic
device". It has 5 elements and 10 aspheric surfaces. The focal length is 3.6 mm at f/2.3, with a
half field of 41.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 350 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop |
| 2 | 2.213 | 0.927 | 1.545 / 56.1 | element 1, asphere |
| 3 | -6.325 | 0.043 | air | asphere |
| 4 | infinity | 0.002 | air |  |
| 5 | 7.062 | 0.213 | 1.669 / 19.4 | element 2, asphere |
| 6 | 2.667 | 0.329 | air | asphere |
| 7 | 3.427 | 0.265 | 1.624 / 22.9 | element 3, asphere |
| 8 | 2.677 | 0.397 | air | asphere |
| 9 | 4.452 | 0.436 | 1.566 / 37.4 | element 4, asphere |
| 10 | -2.89 | 0.53 | air | asphere |
| 11 | 3.97 | 0.372 | 1.534 / 55.9 | element 5, asphere |
| 12 | 1.029 | 0.5 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.267 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -8.3411 | 4.135E-02 | 1.4363E-01 | -1.2221E+00 | 3.8048E+00 | -6.6163E+00 | 6.0701E+00 | -2.3027E+00 |
| 3 | 34.001 | -3.5538E-01 | 1.3288E+00 | -3.9122E+00 | 6.9802E+00 | -6.6404E+00 | 2.8378E+00 | -2.9414E-01 |
| 5 | -11.292 | -3.8498E-01 | 1.6934E+00 | -4.7823E+00 | 7.9582E+00 | -6.7112E+00 | 2.2314E+00 | 0 |
| 6 | -8.3493 | -1.4501E-01 | 8.9531E-01 | -2.3168E+00 | 3.3073E+00 | -2.351E+00 | 6.6802E-01 | 0 |
| 7 | -27.087 | -4.0005E-01 | 3.6965E-01 | 9.1291E-01 | -6.1272E+00 | 1.5805E+01 | -2.3199E+01 | 1.9406E+01 |
| 8 | -23.482 | -3.7175E-01 | 3.9635E-01 | -7.1517E-01 | 1.7378E+00 | -3.7952E+00 | 5.5932E+00 | -5.054E+00 |
| 9 | -7.8382 | 6.8358E-02 | -1.1897E-01 | 1.0114E-01 | -4.7243E-02 | -4.375E-02 | 7.2006E-02 | -4.2214E-02 |
| 10 | -0.14152 | 1.7732E-01 | -5.5958E-02 | 1.9406E-02 | -4.3098E-02 | 3.4891E-02 | -1.3762E-02 | 3.0236E-03 |
| 11 | -3.7794 | -4.6912E-01 | 4.4737E-01 | -3.6259E-01 | 2.1168E-01 | -7.9589E-02 | 1.8906E-02 | -2.7609E-03 |
| 12 | -5.295 | -2.0045E-01 | 1.6765E-01 | -1.0897E-01 | 4.8969E-02 | -1.4982E-02 | 3.0539E-03 | -3.971E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | -8.2951E+00 | 1.3544E+00 |
| 8 | 2.5237E+00 | -5.2341E-01 |
| 9 | 1.1768E-02 | -1.2678E-03 |
| 10 | -3.5961E-04 | 1.7998E-05 |
| 11 | 2.2734E-04 | -8.1088E-06 |
| 12 | 2.9799E-05 | -9.7859E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.6 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.13 | mm | 0.025 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.53 | mm | 0.0522 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -22.7 | mm | 0.182 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.16 | mm | 0.0253 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.72 | mm | 0.0218 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: conic constants.
