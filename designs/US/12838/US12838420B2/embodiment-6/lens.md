# Wide-angle lens, 3 elements, 0.42 mm, f/3.7

- lens: US12838420B2/embodiment-6
- source: US12838420B2
- example: Embodiment 6, in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.42
- f_number: 3.7
- half_field_deg: 76
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens system,
image capturing unit and electronic device". It has 3 elements and 6 aspheric surfaces. The focal
length is 0.42 mm at f/3.7, with a half field of 76 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 20 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 76 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.8213 | 0.143 | 1.534 / 56 | element 1, asphere |
| 2 | 0.3323 | 0.461 | air | asphere |
| 3 | infinity | 0.067 | air | stop |
| 4 | 0.3699 | 0.336 | 1.544 / 56 | element 2, asphere |
| 5 | -0.2527 | 0.11 | air | asphere |
| 6 | -0.2998 | 0.268 | 1.697 / 16.3 | element 3, asphere |
| 7 | -1.4846 | 0.15 | air | asphere |
| 8 | infinity | 0.1 | 1.517 / 64.2 |  |
| 9 | infinity | 0.1391 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -96.3042 | 1.271E-02 | 4.6288E+00 | -4.1264E+01 | 1.662E+02 | -3.3066E+02 | 2.6418E+02 |
| 2 | -0.958655 | 5.4523E+00 | -9.4771E+01 | 4.8188E+03 | -6.9616E+04 | 4.2731E+05 |  |
| 4 | -0.958098 | -3.0031E+00 | 1.3682E+02 | -5.9345E+03 | 1.2632E+05 | -1.196E+06 |  |
| 5 | -0.790378 | 1.8239E+01 | -3.3965E+02 | 6.7962E+03 | -1.28E+05 | 1.4186E+06 | -7.2986E+06 |
| 6 | -1.68259 | 2.864E+01 | -1.0912E+03 | 2.6059E+04 | -5.2687E+05 | 6.3876E+06 | -3.9565E+07 |
| 7 | -99 | 1.047E+01 | -1.6071E+02 | 1.5396E+03 | -1.078E+04 | 5.2523E+04 | -1.2334E+05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.42 | mm | 0.006 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
