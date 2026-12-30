# Camera lens, 8 elements, 7.681 mm, f/1.64

- lens: US12724242B2/table-5
- source: US12724242B2
- example: Table 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.681
- f_number: 1.64
- half_field_deg: 38.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAG OPTICS (CHANGZHOU) CO., LTD. from the patent "Camera optical lens". It has 8
elements and 4 aspheric surfaces. The focal length is 7.681 mm at f/1.64, with a half field of 38.8
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 7.261 behind surface 5, as printed in the patent. The patent counts it from the front of the
  first lens: 12.022 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -12.022 | air | printed place of the stop |
| 2 | -94.999 | 0.631 | 1.5891 / 61.25 | 1 in the patent, element 1 |
| 3 | 6.523 | 2.24 | air | 2 in the patent |
| 4 | 29.728 | 1.89 | 1.7552 / 27.55 | 3 in the patent, element 2 |
| 5 | 145.061 | 7.056 | air | 4 in the patent |
| 6 | 15.372 | 2.675 | 1.6192 / 63.85 | 5 in the patent, element 3, asphere |
| 7 | -10.519 | 0.2 | air | 6 in the patent, asphere |
| 8 | 57.054 | 5.252 | 1.497 / 81.59 | 7 in the patent, element 4 |
| 9 | -8.393 | 0.05 | air | 8 in the patent |
| 10 | -11.409 | 0.25 | 1.7618 / 26.61 | 9 in the patent, element 5 |
| 11 | 18.613 | 0.165 | air | 10 in the patent |
| 12 | 35.218 | 1.315 | 1.8513 / 40.1 | 11 in the patent, element 6, asphere |
| 13 | -60.657 | 1.05 | air | 12 in the patent, asphere |
| 14 | 16.289 | 6.796 | 1.734 / 51.49 | 13 in the patent, element 7 |
| 15 | 23.402 | 2.386 | air | 14 in the patent |
| 16 | -6.045 | 0.81 | 1.8467 / 23.79 | 15 in the patent, element 8 |
| 17 | -8.347 | 0.2 | air | 16 in the patent |
| 18 | infinity | 0.9 | 1.5168 / 64.21 | 17 in the patent |
| 19 | infinity | 0.2 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 6 | 8.1312 | -5.7574E-04 | -2.1811E-05 | 6.0811E-07 | -6.8337E-08 | 1.9317E-09 | -4.2359E-11 | 2.4349E-13 |
| 7 | 0.1829 | 1.0531E-04 | -1.1082E-05 | 2.97E-07 | -2.7739E-08 | 8.6712E-10 | -7.8225E-12 | -3.3555E-13 |
| 12 | 34.105 | 5.629E-04 | -3.9872E-06 | -2.4854E-07 | 1.4357E-08 | 1.8238E-10 | -4.5014E-12 | -3.8498E-13 |
| 13 | -90.058 | 7.1455E-04 | -2.9737E-06 | 1.3028E-07 | 4.2945E-09 | 1.1381E-10 | -5.0029E-12 | -2.0664E-13 |

| surface | A18 | A20 |
|---|---|---|
| 6 | 1.3872E-14 | -1.9386E-15 |
| 7 | -1.1628E-14 | 3.3478E-16 |
| 12 | -6.2337E-15 | 5.7074E-16 |
| 13 | -1.6728E-16 | 4.7221E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.681 | mm | 0.0307 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- Corrected on 2026-12-30: the stop is 7.261 behind surface 5; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The printed distance of 12.022 leads there, and the picture away from
  its middle is only sharp with the stop at this place, in all examples of the patent. At half to
  two thirds of the field the light spot is now 2.6 micrometers (rms radius); before, the light did
  not get through.
