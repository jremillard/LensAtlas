# Telephoto lens, 5 elements, 11.91 mm, f/2.75

- lens: US11982872B2/example-1
- source: US11982872B2
- example: Example 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.91
- f_number: 2.75
- half_field_deg: 9.7
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by TOKYO VISIONARY OPTICS Co., Ltd. from the patent "Imaging lens including five
lenses of +−++−refractive powers". It has 5 elements and 10 aspheric surfaces. The focal length is
11.91 mm at f/2.75, with a half field of 9.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.7286 | 1 | 1.589 / 61.16 | element 1, asphere |
| 2 | -12.4047 | 0.09 | air | asphere |
| 3 | 4.8463 | 1.175 | 1.614 / 25.59 | element 2, asphere |
| 4 | 2.4104 | 0.18 | air | asphere |
| 5 | 2.4761 | 0.492 | 1.535 / 55.69 | element 3, asphere |
| 6 | 3.0368 | 0.3924 | air | asphere |
| 7 | infinity | 1.1143 | air | stop |
| 8 | 115.6829 | 1.4085 | 1.614 / 25.59 | element 4, asphere |
| 9 | -13.8522 | 0.4566 | air | asphere |
| 10 | -8.3631 | 2.5107 | 1.614 / 25.59 | element 5, asphere |
| 11 | -51.3686 | 0.8835 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 2.5869 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.172553E-03 | 6.165251E-05 | -7.362972E-07 | 2.976736E-06 | -2.550669E-07 | 4.686775E-09 | 1.356543E-08 |
| 2 | 0 | -1.196175E-03 | 7.431974E-03 | -7.971779E-03 | 4.817014E-03 | -1.768869E-03 | 4.04666E-04 | -5.641832E-05 |
| 3 | 0 | -1.213192E-02 | 8.825388E-03 | -8.568307E-03 | 4.624669E-03 | -1.372474E-03 | 1.995265E-04 | -4.946437E-06 |
| 4 | 0 | -5.93452E-03 | -6.662036E-02 | 1.390197E-01 | -1.601052E-01 | 1.110389E-01 | -4.759338E-02 | 1.233568E-02 |
| 5 | 0 | 3.682235E-02 | -1.243927E-01 | 2.386784E-01 | -2.640374E-01 | 1.745877E-01 | -7.112081E-02 | 1.739765E-02 |
| 6 | 0 | 3.59702E-02 | -7.263719E-02 | 1.453465E-01 | -1.819259E-01 | 1.340509E-01 | -6.110135E-02 | 1.687075E-02 |
| 8 | 0 | 2.709334E-02 | -2.341859E-02 | 4.733509E-02 | -7.314442E-02 | 6.992674E-02 | -4.212167E-02 | 1.544621E-02 |
| 9 | 0 | 1.603121E-02 | -1.354339E-02 | 5.838272E-03 | 8.114256E-03 | -3.181937E-02 | 4.011657E-02 | -2.660776E-02 |
| 10 | 32.24976 | -8.411104E-03 | 5.593797E-03 | -4.709618E-02 | 1.042907E-01 | -1.275928E-01 | 8.666163E-02 | -2.940056E-02 |
| 11 | 4.127572 | -7.044432E-03 | 1.047301E-03 | -4.783909E-03 | 8.614086E-03 | -8.430702E-03 | 4.862911E-03 | -1.64638E-03 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 4.400111E-06 | -1.473147E-07 |
| 3 | -2.059728E-06 | 1.776412E-07 |
| 4 | -1.77225E-03 | 1.083285E-04 |
| 5 | -2.331559E-03 | 1.304023E-04 |
| 6 | -2.578864E-03 | 1.670938E-04 |
| 8 | -3.146074E-03 | 2.717825E-04 |
| 9 | 9.229927E-03 | -1.318486E-03 |
| 10 | 3.05672E-03 | 4.296079E-04 |
| 11 | 3.022517E-04 | -2.318667E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.91 | mm | 0.0476 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 9.7 deg | 2.05 | mm | 0.041 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
