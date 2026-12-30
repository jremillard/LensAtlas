# Zoom lens, 6 elements, 3.71 to 14.1 mm, f/2.89 to 5.83

- lens: US7880974B2/embodiment-4
- source: US7880974B2
- example: Numerical Embodiment 4, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.71 to 14.1
- f_number: 2.89 to 5.83
- half_field_deg: 47.82 to 15.46
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 6 elements
and 8 aspheric surfaces. The focal length is 3.71 to 14.1 mm at f/2.89 to 5.83, with a half field of
47.82 to 15.46 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 3.71 | 2.89 | 47.82 | 15.179 | 4.014 | 1.9 |
| 2 | 7.22 | 3.8 | 28.37 | 5.27 | 7.717 | 2.374 |
| 3 | 14.1 | 5.83 | 15.46 | 0.826 | 16.597 | 1.9 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.005 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 5.43 | 2.422 | air | asphere |
| 3 | 10.253 | 2.073 | 2.00178 / 19.3 | element 2, asphere |
| 4 | 20.11 | d4 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 6.267 | 2.107 | 1.62263 / 58.2 | element 3, asphere |
| 7 | -10.967 | 0.1 | air | asphere |
| 8 | 12.578 | 1.293 | 1.883 / 40.8 | element 4 |
| 9 | -6.283 | 0.4 | 1.69895 / 30.1 | element 5 |
| 10 | 3.745 | d10 | air |  |
| 11 | 17.651 | 1.787 | 1.61881 / 63.9 | element 6, asphere |
| 12 | -18.654 | d12 | air | asphere |
| 13 | infinity | 0.3 | 1.51872 / 64.2 |  |
| 14 | infinity | 0.72 | air |  |
| 15 | infinity | 0.5 | 1.51872 / 64.2 |  |
| 16 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.59884E-04 | -3.72197E-06 | 7.91757E-08 | -6.20424E-10 |
| 2 | -0.812109 | -2.81792E-04 | 5.87018E-05 | -2.39167E-06 | 4.42154E-08 |
| 3 | 2.10615 | -6.55595E-04 | 2.96301E-05 | -1.37344E-06 | 6.73062E-09 |
| 4 | 12.0906 | -4.78671E-04 | 2.28519E-05 | -1.42379E-06 | 1.259E-08 |
| 6 | 0 | -1.87629E-03 | -1.24179E-04 | 6.58784E-06 | -1.88322E-06 |
| 7 | 0 | -2.42967E-04 | -1.7379E-04 | 2.38709E-05 | -3.4637E-06 |
| 11 | 0 | 1.75855E-03 | -1.22088E-04 | 5.57392E-06 | -1.26236E-07 |
| 12 | 0 | 3.05623E-03 | -1.77526E-04 | 6.43656E-06 | -1.28821E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.71 | mm | 0.0148 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 7.22 | mm | 0.0289 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 14.1 | mm | 0.0564 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Corrected on 2026-12-30: the radius of surface 10 is 3.745; the patent prints 3.754. US7952811B2
  prints the same lens with 3.745. The light spots are then less than half as large at all three
  positions, and the focal length 3.71 comes out (3.712 instead of 3.704).
