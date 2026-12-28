# Wide-angle lens, 4 elements, 0.877 mm, f/1.8

- lens: US10353174B2/embodiment-3
- source: US10353174B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.877
- f_number: 1.8
- half_field_deg: 89.94
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical image
capturing system". It has 4 elements and 8 aspheric surfaces. The focal length is 0.877 mm at f/1.8,
with a half field of 89.94 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 89.9374 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.07910799 | 3.098 | 1.565 / 58 | element 1, asphere |
| 2 | 1.857944684 | 5.966 | air | asphere |
| 3 | 7.806440596 | 9.863 | 1.661 / 20.4 | element 2, asphere |
| 4 | 5.002381741 | 0.055 | air | asphere |
| 5 | infinity | -0.005 | air | stop |
| 6 | 4.127666152 | 0.823 | 1.565 / 58 | element 3, asphere |
| 7 | -2.643454474 | 1.187 | air | asphere |
| 8 | -10.1156364 | 1.58 | 1.565 / 58 | element 4, asphere |
| 9 | -1.481884808 | 0.45 | air | asphere |
| 10 | infinity | 0.85 | 1.517 / 64.13 |  |
| 11 | infinity | 0.534 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -25.92627 | -3.730245E-06 | -2.878063E-07 | 1.579614E-09 | -2.485202E-12 |
| 2 | -0.8240297 | 5.303109E-03 | -8.798417E-05 | 9.720279E-06 | -8.190281E-07 |
| 3 | 1.536112 | 1.502348E-03 | -9.985099E-05 | 3.373301E-06 | -7.729027E-08 |
| 4 | 25.73554 | 1.80407E-03 | -3.955315E-02 | 4.834148E-02 | -5.60186E-02 |
| 6 | -5.571346 | 6.025421E-03 | -1.343825E-02 | -6.536554E-03 | 5.616476E-03 |
| 7 | -3.06847 | -2.644356E-02 | 4.915455E-03 | -1.240711E-02 | -2.086211E-03 |
| 8 | -50 | -1.234871E-02 | 1.964727E-02 | -4.657142E-03 | 3.812161E-04 |
| 9 | -2.057448 | 3.05178E-05 | 1.888134E-03 | 2.346083E-03 | -3.270525E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.8769 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.667043 | mm | 0.0293 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 51.295929 | mm | 0.41 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.973894 | mm | 0.0238 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.873086 | mm | 0.023 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Image height 2.5 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, conic constants, aspheric terms, stop.
- The printed columns '4' and '5' of Table 6 are the two faces of lens 2 (surfaces 3 and 4; surface
  5 is the flat stop, InS/HOS = 0.22164). Element focal lengths are given at the 555 nm reference
  wavelength.
- **Doubtful value** `f_element2` (calculated 52.7037): element focal lengths are computed at the
  555 nm reference wavelength, the indices are d-line values (calculated 52.70, printed 51.30).
