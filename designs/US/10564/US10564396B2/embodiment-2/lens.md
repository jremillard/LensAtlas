# Wide-angle lens, 5 elements, 1.919 mm, f/2.2

- lens: US10564396B2/embodiment-2
- source: US10564396B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.919
- f_number: 2.2
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Five-piece optical lens system
with a wide field of view". It has 5 elements and 10 aspheric surfaces. The focal length is 1.919 mm
at f/2.2, with a half field of 60 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 4.051 | 0.295 | 1.544 / 56 | element 1, asphere |
| 3 | 0.976 | 0.61 | air | asphere |
| 4 | infinity | -0.033 | air | stop |
| 5 | 2.688 | 0.69 | 1.544 / 56 | element 2, asphere |
| 6 | -0.982 | 0.057 | air | asphere |
| 7 | 3.112 | 0.257 | 1.661 / 20.4 | element 3, asphere |
| 8 | 1.258 | 0.126 | air | asphere |
| 9 | 14.066 | 0.796 | 1.544 / 56 | element 4, asphere |
| 10 | -1.244 | 0.607 | air | asphere |
| 11 | -8.523 | 0.551 | 1.661 / 20.4 | element 5, asphere |
| 12 | 1.824 | 0.296 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 9.9703 | 2.454E-01 | -2.7077E-01 | 1.8769E-01 | -1.406E-01 | 5.8117E-02 | -1.2442E-02 |
| 3 | 0.45767 | 4.7916E-01 | 2.8308E-01 | -8.6301E-01 | 6.1313E+00 | -1.8359E+01 | 2.9925E+01 |
| 5 | 0.43128 | -4.3049E-02 | 2.2749E-01 | -2.8478E+00 | 1.0406E+01 | -2.077E+01 | 1.4956E+01 |
| 6 | -2.5638 | -2.5289E-01 | 3.2966E-01 | -1.4487E+00 | 1.6093E+00 | 4.0124E-01 | -2.229E+00 |
| 7 | 9.0561 | -5.7674E-01 | 1.2473E+00 | -2.8957E+00 | 3.8208E+00 | -2.845E+00 | 9.5889E-01 |
| 8 | -8.0197 | -1.7138E-01 | 4.9603E-01 | -7.7091E-01 | 6.6802E-01 | -2.7433E-01 | 2.9936E-02 |
| 9 | 61.41 | 9.0828E-02 | -9.8237E-02 | 3.2678E-01 | -5.0485E-01 | 3.8362E-01 | -1.2785E-01 |
| 10 | -1.3128 | 8.927E-03 | 2.5339E-02 | 1.9677E-02 | -1.2408E-01 | 1.6765E-01 | -5.798E-02 |
| 11 | -111.38 | -3.9216E-01 | 2.0615E-01 | -1.4561E-01 | 1.6493E-02 | -9.142E-03 | 1.2639E-02 |
| 12 | -15.351 | -1.4824E-01 | 7.5186E-02 | -3.166E-02 | 6.075E-03 | -2.84E-04 | -3.3E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.919 | mm | 0.00768 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.44 | mm | 0.0195 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.41 | mm | 0.0113 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.35 | mm | 0.0268 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.13 | mm | 0.017 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.2 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element3` (calculated -3.38106): printed f3 is about 1% off the listed radii
  and index (n=1.661 element), apparently computed with another index.
