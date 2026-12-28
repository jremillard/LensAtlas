# Wide-angle lens, 6 elements, 1.91 mm, f/1.8

- lens: US9645359B2/embodiment-4
- source: US9645359B2
- example: Embodiment 4, TABLE-US-00011 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.91
- f_number: 1.8
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Ability Opto-Electronics Technology Co. Ltd. from the patent "Optical image
capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 1.91 mm at f/1.8,
with a half field of 70 degrees.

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
- Half field: 69.9995 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.80354 | 0.900431 | 1.565 / 58 | element 1, asphere |
| 2 | 1.9045 | 3.614206 | air | asphere |
| 3 | 4.02666 | 0.98387 | 1.65 / 21.4 | element 2, asphere |
| 4 | 4.95498 | 0.607146 | air | asphere |
| 5 | infinity | 0.013759 | air | stop |
| 6 | 5.48435 | 2.099089 | 1.565 / 58 | element 3, asphere |
| 7 | -1.9303 | 0.049996 | air | asphere |
| 8 | -9.65896 | 0.275138 | 1.65 / 21.4 | element 4, asphere |
| 9 | 21.00028 | 0.409845 | air | asphere |
| 10 | -10.72 | 1.348959 | 1.565 / 58 | element 5, asphere |
| 11 | -4.58508 | 1.62446 | air | asphere |
| 12 | 3.12747 | 0.775098 | 1.65 / 21.4 | element 6, asphere |
| 13 | 2.69211 | 0.4 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.072182 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -13.923953 | 3.00321E-03 | -1.95765E-04 | 4.40544E-06 | 4.09593E-08 | -3.48139E-09 | 4.39884E-11 |
| 2 | -0.545733 | -8.83606E-04 | 1.30352E-03 | -1.3609E-04 | -1.36686E-06 | 3.45826E-10 | -7.56369E-12 |
| 3 | 2.606556 | 1.36873E-02 | 1.42238E-03 | 4.13337E-04 | 5.66462E-06 | 1.09523E-10 | -7.03417E-12 |
| 4 | 12.746893 | 3.60605E-02 | 7.04286E-03 | 4.12159E-03 | -7.69316E-05 | -6.90636E-09 | -8.2168E-12 |
| 6 | -11.152648 | 2.6008E-02 | 1.22129E-03 | -3.46058E-03 | -1.17136E-04 | -7.00247E-09 | -8.21584E-12 |
| 7 | 0.100549 | 5.3873E-03 | 5.19589E-04 | -1.16996E-03 | 5.78884E-04 | -5.70993E-09 | -8.1152E-12 |
| 8 | 11.670428 | -4.70155E-02 | -4.69167E-03 | -5.34117E-04 | -8.11247E-04 | -7.87837E-09 | -8.35936E-12 |
| 9 | 49.334295 | -1.69719E-02 | 1.84997E-03 | 2.04619E-04 | -7.70103E-05 | 1.70088E-09 | -6.86315E-12 |
| 10 | 16.302725 | 1.65338E-02 | 7.43704E-04 | -3.77034E-04 | 4.54899E-05 | -2.26373E-08 | 2.55333E-11 |
| 11 | 1.628696 | -9.63779E-03 | 1.64466E-03 | -3.24002E-04 | 2.54056E-05 | 6.56173E-06 | -2.37713E-11 |
| 12 | -6.403305 | -3.57786E-02 | -1.61391E-02 | 3.0698E-03 | -1.34801E-04 | -2.81332E-09 | -1.57334E-11 |
| 13 | -3.578007 | -4.10993E-02 | 6.68948E-03 | -8.55436E-04 | 5.24931E-05 | -1.11267E-06 | -9.52615E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.90962 | mm | 0.00764 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.14302 | mm | 0.0331 | printed | TABLE-US-00011 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 23.0983 | mm | 0.185 | printed | TABLE-US-00011 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.80652 | mm | 0.0225 | printed | TABLE-US-00011 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -10.0582 | mm | 0.0805 | printed | TABLE-US-00011 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 13.0942 | mm | 0.105 | printed | TABLE-US-00011 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -99.986 | mm | 0.8 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  conic constants, aspheric terms.
- **Doubtful value** `f_element2` (calculated 23.3265): patent's element focal lengths are for its
  555 nm reference wavelength.
- **Doubtful value** `f_element4` (calculated -10.1426): same 555 nm reference.
