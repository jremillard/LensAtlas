# Miniature camera lens, 4 elements, 2.628 mm, f/2.42

- lens: US11480758B2/embodiment-2
- source: US11480758B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.628
- f_number: 2.42
- half_field_deg: 40.57
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens from the patent "Optical image capturing system". It has 4 elements and 8
aspheric surfaces. The focal length is 2.628 mm at f/2.42, with a half field of 40.57 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.5655 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.9 | 2.001 / 25.44 |  |
| 2 | infinity | 0.079 | air |  |
| 3 | infinity | -0.005 | air | stop |
| 4 | 2.011534376 | 0.724 | 1.5365 / 55.885 | element 1, asphere |
| 5 | -2.245428184 | 0.052 | air | asphere |
| 6 | -15.16428761 | 0.201 | 1.661 / 20.39 | element 2, asphere |
| 7 | 3.656060391 | 0.411 | air | asphere |
| 8 | -1.808139481 | 0.715 | 1.5365 / 55.885 | element 3, asphere |
| 9 | -0.723417212 | 0.035 | air | asphere |
| 10 | 3.251740212 | 0.566 | 1.5365 / 55.885 | element 4, asphere |
| 11 | 0.695171313 | 0.385 | air | asphere |
| 12 | infinity | 0.21 | air |  |
| 13 | infinity | 0.468 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | -105.5302 | 1.544889E+00 | -1.699897E+01 | 1.541496E+02 | -1.007372E+03 | 4.418588E+03 | -1.251639E+04 | 2.173795E+04 |
| 5 | -33.20822 | -3.488536E-01 | -7.916512E-01 | 5.191618E+00 | -1.159425E+01 | 1.622544E+01 | -2.196937E+01 | 1.619696E+01 |
| 6 | 68.23128 | 1.360689E-01 | -3.006572E+00 | 1.7702E+01 | -6.806193E+01 | 1.960053E+02 | -3.795478E+02 | 4.337228E+02 |
| 7 | -128.3688 | 4.729464E-01 | -3.038738E+00 | 1.535044E+01 | -6.057158E+01 | 1.714816E+02 | -3.175374E+02 | 3.589806E+02 |
| 8 | -6.261868 | -1.447585E-01 | 1.974023E+00 | -1.902085E+01 | 9.696502E+01 | -3.034269E+02 | 5.921085E+02 | -7.040126E+02 |
| 9 | -1.026755 | 4.291564E-01 | -5.381552E-01 | -4.41017E-01 | 2.499179E+00 | -2.705181E+00 | -5.703397E-01 | 3.18867E+00 |
| 10 | -207.5678 | 1.362519E-01 | -1.060854E+00 | 2.231366E+00 | -2.724473E+00 | 2.085101E+00 | -1.000009E+00 | 2.898341E-01 |
| 11 | -4.716032 | -1.427517E-01 | 7.674481E-02 | -1.617988E-02 | -1.282651E-02 | 1.18454E-02 | -4.688743E-03 | 1.071571E-03 |

| surface | A18 | A20 |
|---|---|---|
| 4 | -2.095042E+04 | 8.605635E+03 |
| 5 | 0 | 0 |
| 6 | -2.531546E+02 | 5.494106E+01 |
| 7 | -2.230358E+02 | 5.778849E+01 |
| 8 | 4.694851E+02 | -1.350431E+02 |
| 9 | -2.1354E+00 | 4.396995E-01 |
| 10 | -4.5997E-02 | 3.026761E-03 |
| 11 | -1.390997E-04 | 7.991373E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.6276 | mm | 0.0105 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.096 | mm | 0.0168 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.399 | mm | 0.0352 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.82 | mm | 0.0146 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.781 | mm | 0.0142 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  conic constants.
- **Doubtful value** `f_element2` (calculated -4.43777): -4.399 vs -4.438; matches n about 1.667
  instead of the printed 1.661.
