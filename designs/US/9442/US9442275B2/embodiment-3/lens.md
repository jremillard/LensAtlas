# Miniature camera lens, 6 elements, 4.567 mm, f/1.8

- lens: US9442275B2/embodiment-3
- source: US9442275B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.567
- f_number: 1.8
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical
image capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 4.567 mm at
f/1.8, with a half field of 40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.01239 behind surface 3, as printed in the patent. The patent counts it from the front of
  the first lens: 0.40716 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.40716 | air | printed place of the stop |
| 2 | 2.27307 | 0.394773 | 1.565 / 58 | element 1, asphere |
| 3 | 4.65508 | 0.136967 | air | asphere |
| 4 | 3.59593 | 0.453114 | 1.514 / 56.8 | element 2, asphere |
| 5 | 5.6749 | 0.397828 | air | asphere |
| 6 | -5.77552 | 0.200007 | 1.65 / 21.4 | element 3, asphere |
| 7 | -18.0473 | 0.119083 | air | asphere |
| 8 | 5.72257 | 0.328248 | 1.53 / 55.8 | element 4, asphere |
| 9 | 8.57553 | 0.243133 | air | asphere |
| 10 | -10.1296 | 1.316284 | 1.565 / 58 | element 5, asphere |
| 11 | -1.90329 | 1.082655 | air | asphere |
| 12 | -3.38047 | 0.485365 | 1.54 / 49.7 | element 6, asphere |
| 13 | 3.41628 | 0.4 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.231045 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.688613 | -1.09361E-02 | 3.49234E-03 | -2.83966E-03 | 1.98391E-03 | 0 | 0 |
| 3 | -19.915022 | 9.83843E-03 | 6.28308E-03 | 3.53996E-03 | 5.67911E-04 | 0 | 0 |
| 4 | -13.44476 | 2.20904E-02 | 5.32584E-03 | 5.2828E-03 | -9.47909E-04 | 0 | 0 |
| 5 | 7.106845 | -1.48147E-02 | -9.06469E-04 | -2.70656E-03 | -8.02943E-05 | 0 | 0 |
| 6 | -40.457117 | -2.83855E-02 | 1.22031E-03 | -4.70092E-03 | 5.65341E-04 | 0 | 0 |
| 7 | 1.183058 | -4.69319E-03 | 1.17297E-02 | 3.56253E-03 | -2.70168E-04 | 0 | 0 |
| 8 | -49.998983 | -4.68223E-02 | -1.2752E-02 | 1.53523E-02 | -3.14722E-03 | 0 | 0 |
| 9 | -49.998565 | -3.67367E-02 | -2.41578E-02 | 3.23851E-04 | 3.45202E-03 | 0 | 0 |
| 10 | -9.182223 | -1.57972E-02 | -4.89652E-03 | -1.19851E-02 | -7.66093E-04 | 4.39237E-03 | -8.88106E-04 |
| 11 | -2.455477 | -1.9363E-02 | -1.75618E-03 | -4.9876E-04 | 5.81798E-05 | 2.77543E-05 | 8.31965E-07 |
| 12 | -8.067073 | -5.69836E-02 | 4.56807E-03 | 5.69979E-04 | -5.99545E-05 | -1.99383E-05 | 1.16609E-06 |
| 13 | -15.880321 | -1.71781E-02 | 1.15717E-03 | -5.45157E-05 | -2.63177E-06 | 7.42974E-08 | -2.69447E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5675 | mm | 0.0183 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.39429 | mm | 0.0592 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 17.7215 | mm | 0.142 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -13.0428 | mm | 0.104 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 31.1067 | mm | 0.249 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.90877 | mm | 0.0313 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.0583 | mm | 0.0245 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 40 deg | 3.913 | mm | 0.0783 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, aspheric terms.
- **Doubtful value** `f_element3` (calculated -13.1516): printed focal lengths are for the 555 nm
  reference wavelength while the indices are d-line values (printed -13.04, d-line calc -13.15;
  high-dispersion element).
- Corrected on 2026-12-30: the stop is 0.01239 behind surface 3; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the first and the
  second lens, and the printed distance of 0.40716 leads there.
