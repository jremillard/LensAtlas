# Miniature camera lens, 6 elements, 3.516 mm, f/2.8

- lens: US11402613B2/embodiment-2
- source: US11402613B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.516
- f_number: 2.8
- half_field_deg: 42.29
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.516 mm at f/2.8, with a half field of
42.29 degrees.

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
- Half field: 42.29 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | stop in the patent, stop |
| 2 | 1.371 | 0.466 | 1.5439 / 55.95 | 1 in the patent, element 1, asphere |
| 3 | 3.139 | 0.107 | air | 2 in the patent, asphere |
| 4 | 5.972 | 0.54 | 1.5439 / 55.95 | 3 in the patent, element 2, asphere |
| 5 | -11.77 | 0.291 | air | 4 in the patent, asphere |
| 6 | -2.624 | 0.3 | 1.5672 / 37.49 | 5 in the patent, element 3, asphere |
| 7 | -0.854 | 0.055 | air | 6 in the patent, asphere |
| 8 | -1.129 | 0.281 | 1.6713 / 19.24 | 7 in the patent, element 4, asphere |
| 9 | 3.702 | 0.151 | air | 8 in the patent, asphere |
| 10 | 3.858 | 0.678 | 1.6713 / 19.24 | 9 in the patent, element 5, asphere |
| 11 | -3.089 | 0.173 | air | 10 in the patent, asphere |
| 12 | 12.097 | 0.517 | 1.5843 / 28.25 | 11 in the patent, element 6, asphere |
| 13 | 1.358 | 0.3 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.252 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.66028 | -7.5865E-02 | 2.2542E-01 | -1.3738E+00 | 2.0135E+00 | -4.6573E-01 | 6.0412E-01 | -3.1561E+00 |
| 3 | 0 | -9.9925E-02 | 2.6304E-02 | -1.5862E+00 | 2.3436E+00 | 7.2658E-02 | 1.1755E+00 | -1.5932E-01 |
| 4 | 0 | -9.6191E-02 | 6.5569E-02 | -1.7785E+00 | 2.6442E+00 | 1.4779E+00 | -6.0193E-01 | -9.8474E-02 |
| 5 | 0 | -5.79E-02 | -2.9526E-01 | 7.5229E-01 | -1.2837E+00 | -4.4174E-01 | 2.7688E-01 | 2.7999E+00 |
| 6 | 5.1997 | -1.7567E-01 | 7.4315E-02 | -2.6566E-01 | 2.265E-01 | -4.3297E-01 | -1.6103E+00 | -1.0716E+00 |
| 7 | -11.973 | -2.0682E-01 | 5.6213E-02 | 2.0435E-02 | 2.3463E-02 | -2.7589E-01 | -1.9683E-01 | 3.7555E-01 |
| 8 | -23.939 | -9.5064E-02 | 5.3601E-02 | -9.3863E-01 | 1.7132E+00 | -2.4615E+00 | 2.313E+00 | -7.8089E-01 |
| 9 | 0 | -2.6828E-01 | 5.6293E-01 | -1.4131E+00 | 1.878E+00 | -1.4911E+00 | 6.2987E-01 | -1.0221E-01 |
| 10 | 0 | -4.5284E-02 | -1.8608E-02 | -6.6961E-02 | 1.3029E-01 | -1.2553E-01 | 5.005E-02 | -6.7016E-03 |
| 11 | -5.6777 | 2.4922E-01 | -5.4174E-01 | 5.3606E-01 | -2.8405E-01 | 8.2899E-02 | -1.2533E-02 | 7.6411E-04 |
| 12 | 17.543 | -1.0823E-01 | -2.943E-01 | 3.7774E-01 | -1.7415E-01 | 2.3731E-02 | 8.9193E-03 | -4.1696E-03 |
| 13 | -2.9488 | -2.1706E-01 | 8.2548E-02 | 2.5533E-02 | -4.4412E-02 | 2.2628E-02 | -6.3073E-03 | 1.0241E-03 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | 0 | 0 |
| 12 | 6.4677E-04 | -3.6399E-05 |
| 13 | -9.0833E-05 | 3.4034E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.516 | mm | 0.0141 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.29 deg | 3.238 | mm | 0.0648 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (calculated 4.09424): the printed height is that without distortion.
