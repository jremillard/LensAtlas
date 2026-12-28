# Miniature camera lens, 4 elements, 2.54 mm, f/2.06

- lens: US11454784B2/embodiment-2
- source: US11454784B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.54
- f_number: 2.06
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 4 elements and 8 aspheric surfaces. The focal length is 2.54 mm at f/2.06, with a half field of
40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.15 | air | stop in the patent, stop |
| 2 | 1.078 | 0.47 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 3.192 | 0.286 | air | 2 in the patent, asphere |
| 4 | -6.006 | 0.226 | 1.661 / 20.53 | 3 in the patent, element 2, asphere |
| 5 | -16.016 | 0.139 | air | 4 in the patent, asphere |
| 6 | -2.003 | 0.472 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | -0.924 | 0.33 | air | 6 in the patent, asphere |
| 8 | 1.531 | 0.278 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | 0.703 | 0.507 | air | 8 in the patent, asphere |
| 10 | infinity | 0.11 | 1.5168 / 64.17 | 9 in the patent |
| 11 | infinity | 0.307 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -7.8481 | 7.8001E-01 | -1.4237E+00 | 1.6585E+00 | 5.6533E+00 | -3.445E+01 | 7.3967E+01 | -6.2849E+01 |
| 3 | 6.5977 | -6.6046E-02 | -3.4297E-01 | 1.6795E+00 | -1.4411E+01 | 4.7156E+01 | -8.3837E+01 | 5.4591E+01 |
| 4 | 66.292 | -4.6386E-01 | 2.2484E-01 | -7.0369E+00 | 3.7612E+01 | -1.3644E+02 | 2.7679E+02 | -2.1696E+02 |
| 5 | -15880 | -1.9137E-01 | -4.8321E-01 | 3.1836E+00 | -1.502E+01 | 3.8493E+01 | -4.6973E+01 | 2.5774E+01 |
| 6 | -1.9213 | 1.0384E-01 | -9.5723E-01 | 6.8998E+00 | -2.0852E+01 | 3.3866E+01 | -2.872E+01 | 9.8202E+00 |
| 7 | -0.73864 | -2.2055E-01 | 1.4369E+00 | -4.4031E+00 | 1.0249E+01 | -1.2116E+01 | 6.7657E+00 | -1.4508E+00 |
| 8 | -23.454 | -7.5081E-01 | 9.4582E-01 | -7.3063E-01 | 3.6148E-01 | -1.0659E-01 | 1.6802E-02 | -1.0874E-03 |
| 9 | -5.8923 | -3.9019E-01 | 4.0378E-01 | -2.8941E-01 | 1.3162E-01 | -3.6797E-02 | 5.5488E-03 | -3.3021E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.54 | mm | 0.0102 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.0 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (calculated 2.19703): the printed height may be that of the image sensor,
  or a rounded field angle.
