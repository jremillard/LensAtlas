# Wide-angle lens, 3 elements, 0.226 mm, f/2.84

- lens: US12276863B2/example-6
- source: US12276863B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.226
- f_number: 2.84
- half_field_deg: 61.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup
apparatus". It has 3 elements and 3 aspheric surfaces. The focal length is 0.226 mm at f/2.84, with
a half field of 61.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 5 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 61.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | 1.5168 / 64.2 |  |
| 2 | infinity | 0.045 | 1.515 / 54 | element 1 |
| 3 | 0.1149 | 0.14 | air | asphere |
| 4 | 0.1755 | 0.096 | 1.515 / 54 | element 2, asphere |
| 5 | infinity | 0.1 | 1.5168 / 64.2 |  |
| 6 | infinity | 0.098 | air | stop |
| 7 | 0.1943 | 0.105 | 1.515 / 54 | element 3, asphere |
| 8 | infinity | 0.414 | 1.5168 / 64.2 |  |
| 9 | infinity | 0.02 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -8.38246 | 4.47212E+02 | -4.82082E+04 | 3.54964E+06 | -1.58303E+08 | 3.76729E+09 | -3.72323E+10 |
| 4 | -1.3588 | 1.56995E+02 | -4.30232E+04 | 6.73782E+06 | -5.77854E+08 | 2.48373E+10 | -4.33446E+11 |
| 7 | -21.0248 | 1.20066E+02 | -1.10557E+04 | 6.07621E+05 | -1.93372E+07 | 3.27476E+08 | -2.27986E+09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.226 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -0.223 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 0.341 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.377 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 61.1 deg | 0.28 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: object distance.
