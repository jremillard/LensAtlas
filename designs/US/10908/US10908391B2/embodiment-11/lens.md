# Infrared lens, 4 elements, 3.86 mm, f/1.45

- lens: US10908391B2/embodiment-11
- source: US10908391B2
- example: Embodiment 11, TABLE-US-00030 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 3.86
- f_number: 1.45
- half_field_deg: 35.5
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens assembly, image
capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length
is 3.86 mm at f/1.45, with a half field of 35.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 700 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.832 | 1.03 | 1.634 / 20.4 | element 1, asphere |
| 2 | 4.848 | 0.196 | air | asphere |
| 3 | infinity | 0.478 | air | stop |
| 4 | -2.916 | 0.246 | 1.634 / 20.4 | element 2, asphere |
| 5 | -14.597 | -0.064 | air | asphere |
| 6 | infinity | 0.178 | air |  |
| 7 | 7.805 | 0.855 | 1.634 / 20.4 | element 3, asphere |
| 8 | -4.898 | 0.543 | air | asphere |
| 9 | 1.558 | 0.485 | 1.594 / 26 | element 4, asphere |
| 10 | 1.154 | 0.5 | air | asphere |
| 11 | infinity | 0.21 | 1.508 / 64.2 |  |
| 12 | infinity | 0.331 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.7074 | 3.9754E-02 | 5.7041E-02 | -1.1943E-01 | 1.3516E-01 | -8.4216E-02 | 2.7724E-02 | -3.7578E-03 |
| 2 | -97.097 | 1.0371E-01 | -1.4969E-01 | 2.0262E-01 | -2.0963E-01 | 1.438E-01 | -5.8533E-02 | 1.0174E-02 |
| 4 | 5.0637 | -1.9049E-01 | 6.4918E-01 | -1.3257E+00 | 1.7213E+00 | -1.2469E+00 | 4.5739E-01 | -6.197E-02 |
| 5 | -90 | -4.4647E-01 | 1.0772E+00 | -1.728E+00 | 1.7654E+00 | -9.9936E-01 | 2.7837E-01 | -2.6994E-02 |
| 7 | 1.5477 | -2.8317E-01 | 8.5391E-02 | 1.1385E+00 | -3.7764E+00 | 6.016E+00 | -5.5581E+00 | 3.0487E+00 |
| 8 | -1.4853 | -2.1393E-01 | 3.1069E-01 | -5.3029E-01 | 6.8891E-01 | -5.9634E-01 | 3.2639E-01 | -1.0614E-01 |
| 9 | -4.8741 | -3.2453E-01 | 1.3588E-01 | -4.6932E-02 | 2.3882E-02 | -9.3968E-03 | 2.1914E-03 | -2.9322E-04 |
| 10 | -1.651 | -3.4447E-01 | 2.1804E-01 | -1.0547E-01 | 3.5712E-02 | -7.9151E-03 | 1.0792E-03 | -8.047E-05 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | -9.2466E-01 | 1.1953E-01 |
| 8 | 1.8515E-02 | -1.3281E-03 |
| 9 | 2.099E-05 | -6.2488E-07 |
| 10 | 2.3464E-06 | 1.54E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.86 | mm | 0.0154 | printed | TABLE-US-00030 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.1 | mm | 0.051 | printed | TABLE-US-00030 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.79 | mm | 0.0463 | printed | TABLE-US-00030 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.87 | mm | 0.039 | printed | TABLE-US-00030 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -13.53 | mm | 0.108 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
