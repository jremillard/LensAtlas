# Wide-angle lens, 5 elements, 0.833 mm, f/1.8

- lens: US12791830B2/embodiment-1
- source: US12791830B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.833
- f_number: 1.8
- half_field_deg: 97
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 5
elements and 8 aspheric surfaces. The focal length is 0.833 mm at f/1.8, with a half field of 97
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.862 behind surface 7, as printed in the patent. The patent counts it from the front of the
  first lens: 4.944 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 97 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -4.944 | air | printed place of the stop |
| 2 | 8.014 | 0.6 | 1.9108 / 35.25 | 1 in the patent, element 1 |
| 3 | 2.072 | 0.683 | air | 2 in the patent |
| 4 | 1.08 | 0.571 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | 0.627 | 1.473 | air | 4 in the patent, asphere |
| 6 | -4.838 | 0.755 | 1.6613 / 20.37 | 5 in the patent, element 3, asphere |
| 7 | -1.577 | 0.803 | air | 6 in the patent, asphere |
| 8 | 2.893 | 0.4 | 1.6613 / 20.37 | 7 in the patent, element 4, asphere |
| 9 | 1.188 | 0 | air | 8 in the patent, asphere |
| 10 | 1.188 | 1.041 | 1.5444 / 55.82 | 9 in the patent, element 5, asphere |
| 11 | -1.359 | 1.324 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.5233 / 54.52 | 11 in the patent |
| 13 | infinity | 0.141 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | -1.0375 | 1.8323E-01 | -2.1284E-01 | 3.9976E-01 | -5.8386E-01 | 4.278E-01 | -1.7345E-01 | 4.0246E-02 |
| 5 | -1.5894 | 8.5413E-01 | -6.3563E-01 | 8.5919E-01 | -2.8701E+00 | 4.1012E+00 | -2.9438E+00 | 1.1485E+00 |
| 6 | -10.552 | 5.6484E-02 | -6.2694E-02 | 1.8574E-01 | -2.8794E-01 | 2.2561E-01 | -7.4119E-02 | -5.3055E-03 |
| 7 | -4.4364 | -1.1058E-02 | -9.8479E-03 | 7.8703E-02 | -2.0424E-01 | 2.8362E-01 | -2.2565E-01 | 1.044E-01 |
| 8 | -21.986 | 3.1783E-01 | 5.5479E-02 | -5.1333E+00 | 3.6893E+01 | -1.7397E+02 | 5.6012E+02 | -1.1729E+03 |
| 9 | -0.2199 | 1.2657E+00 | -1.2733E+00 | -3.353E+00 | 2.1133E+01 | -9.8371E+01 | 3.0865E+02 | -5.6654E+02 |
| 10 | -0.2199 | 1.2657E+00 | -1.2733E+00 | -3.353E+00 | 2.1133E+01 | -9.8371E+01 | 3.0865E+02 | -5.6654E+02 |
| 11 | -0.9295 | 6.286E-02 | -6.0132E-01 | 4.6371E+00 | -2.0955E+01 | 5.9948E+01 | -1.1064E+02 | 1.2951E+02 |

| surface | A18 | A20 |
|---|---|---|
| 4 | -5.0341E-03 | 2.6406E-04 |
| 5 | -2.3268E-01 | 1.9071E-02 |
| 6 | 9.2509E-03 | -1.6162E-03 |
| 7 | -2.6502E-02 | 2.8836E-03 |
| 8 | 1.4271E+03 | -7.5666E+02 |
| 9 | 5.4891E+02 | -2.1926E+02 |
| 10 | 5.4891E+02 | -2.1926E+02 |
| 11 | -8.7926E+01 | 2.6656E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.833 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.207 | mm | 0.0257 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.933 | mm | 0.0395 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.21 | mm | 0.0257 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.336 | mm | 0.0267 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.357 | mm | 0.0109 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Image height 1.382 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `f_element3` (calculated 3.23938): patent's focal lengths of high-dispersion
  (nd 1.66) elements differ about 0.7-1% from the printed nd (apparently computed at the stated 550
  nm).
- Corrected on 2026-12-30: the stop is 0.862 behind surface 7; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the third and the
  fourth lens, and the printed distance of 4.944 leads there. At half to two thirds of the field the
  light spot is now 2 micrometers (rms radius); before, the light did not get through.
