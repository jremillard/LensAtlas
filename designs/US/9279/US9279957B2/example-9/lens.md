# Miniature camera lens, 5 elements, 5.956 mm

- lens: US9279957B2/example-9
- source: US9279957B2
- example: Example 9, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.956
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
including the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is 5.956
mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.12444 | 0.546 | 1.54488 / 54.87 | element 1, asphere |
| 2 | 252.97534 | 0.03 | air | asphere |
| 3 | infinity | 0.069 | air | stop |
| 4 | -18.78836 | 0.227 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 2.25616 | 0.243 | air | asphere |
| 6 | 506.45581 | 0.253 | 1.63351 / 23.63 | element 3, asphere |
| 7 | 4.3656 | 0.506 | air | asphere |
| 8 | -99.83715 | 0.506 | 1.63351 / 23.63 | element 4, asphere |
| 9 | -1.70702 | 0.1 | air | asphere |
| 10 | -2.17464 | 0.253 | 1.54488 / 54.87 | element 5, asphere |
| 11 | 3.61429 | 0.5 | air | asphere |
| 12 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 13 | infinity | 1.74 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.30622698 | -8.631537E-03 | -2.9322827E-03 | -2.8236519E-01 | 3.6582042E-01 | -4.2487703E-01 | -2.2631039E-01 | -2.0344291E-02 |
| 2 | 0.00000899999999993 | 1.0299728E-02 | -3.3338883E-02 | -3.5854402E-01 | -2.1599412E-01 | -4.4977846E-01 | 2.560014E+00 | -1.9687116E+00 |
| 4 | 8.8073731 | 4.1860316E-01 | 2.4161475E-01 | -7.608367E-01 | -7.7068397E-01 | 2.7743135E-01 | 2.0383002E+00 | 7.4259109E-01 |
| 5 | 2.1182039 | 4.6995645E-01 | 1.5149631E+00 | -2.710144E+00 | 1.3698992E+01 | -3.8132984E+01 | 5.1107685E+01 | -2.7851932E+01 |
| 6 | -0.38118379 | -1.9777356E-01 | 1.5104859E+00 | -1.5044509E+00 | 1.4799995E+00 | 1.8815842E+01 | -1.1654772E+02 | 1.7961509E+02 |
| 7 | -0.000000209999999945 | -1.3815608E-01 | 8.2457564E-01 | -4.9516542E-01 | 2.311941E+00 | -1.5309306E+01 | 2.6135941E+01 | -1.0762516E+01 |
| 8 | -0.67741896 | -7.2840681E-02 | 1.5663313E-01 | 9.8367802E-02 | -2.7569022E-01 | 1.7783105E-01 | -4.9261478E-02 | 3.9419268E-03 |
| 9 | -3.629201 | 1.1379689E-01 | -1.7291781E-02 | 2.9845655E-02 | 1.7970251E-04 | -2.1611961E-02 | 4.0098433E-03 | 1.4790761E-03 |
| 10 | -15.000002 | -4.4092972E-02 | 9.9278653E-02 | -7.792245E-02 | 2.096782E-02 | 4.6775947E-03 | -9.1757326E-04 | -4.2752923E-04 |
| 11 | -0.86999414 | -1.831523E-01 | 1.3758774E-01 | -9.054224E-02 | 4.2054637E-02 | -1.3115957E-02 | 2.7031329E-03 | -1.9876871E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.956 | mm | 0.0238 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
