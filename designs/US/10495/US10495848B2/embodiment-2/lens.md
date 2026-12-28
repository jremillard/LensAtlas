# Miniature camera lens, 6 elements, 3.976 mm, f/1.8

- lens: US10495848B2/embodiment-2
- source: US10495848B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.976
- f_number: 1.8
- half_field_deg: 41.45
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.976 mm at f/1.8, with a half field of
41.45 degrees.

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
- Half field: 41.45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.15 | air | stop in the patent, stop |
| 2 | 2.746 | 0.47 | 1.544 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 3.359 | 0.105 | air | 2 in the patent, asphere |
| 4 | 6.442 | 0.408 | 2.107569 / 70 | 3 in the patent, element 2, asphere |
| 5 | 303.139 | 0.144 | air | 4 in the patent, asphere |
| 6 | -4.941 | 0.29 | 1.615 / 25.3 | 5 in the patent, element 3, asphere |
| 7 | -2.666 | 0.179 | air | 6 in the patent, asphere |
| 8 | -1.785 | 0.247 | 1.615 / 25.3 | 7 in the patent, element 4, asphere |
| 9 | -8.1 | 0.105 | air | 8 in the patent, asphere |
| 10 | 5.325 | 0.572 | 1.71 / 59.79 | 9 in the patent, element 5, asphere |
| 11 | -2.4 | 0.735 | air | 10 in the patent, asphere |
| 12 | -2.533 | 0.289 | 1.526 / 53.1 | 11 in the patent, element 6, asphere |
| 13 | 3.591576 | 0.734 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.601 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 2.7415 | 4.6745889E-02 | -8.7694568E-02 | 3.743955E-03 | -5.013561E-03 | 3.5296611E-02 | -2.3190147E-02 | -4.263537E-03 |
| 3 | 6.0377 | -1.6676959E-01 | 2.1850738E-02 | -5.1639598E-02 | 7.90044E-03 | 2.943906E-03 | 5.88495E-04 | -2.653314E-03 |
| 4 | 21.463 | -2.0813306E-01 | 1.9743311E-02 | 2.5299516E-02 | -1.5937081E-02 | 1.3140945E-02 | -1.022851E-02 | 2.437905E-03 |
| 5 | 0 | -7.9810033E-02 | -1.4140545E-01 | 1.6191925E-01 | -5.4710112E-02 | 2.445872E-03 | -8.73089E-04 | 5.21E-04 |
| 6 | -69.595 | -3.5888491E-02 | -1.8614217E-01 | 1.3040363E-01 | 1.46503E-04 | -1.0980401E-02 | -3.401539E-03 | 1.462653E-03 |
| 7 | -2.1323 | -3.1574214E-02 | -6.9640161E-02 | 8.4611922E-02 | -1.9561826E-02 | 2.22614E-03 | -2.080748E-03 | 3.95506E-04 |
| 8 | -0.29882 | -5.056994E-03 | 5.1547478E-02 | 3.0913782E-02 | -1.105068E-02 | -4.602319E-03 | 2.30189E-03 | -1.84E-04 |
| 9 | 20.512 | -7.8396955E-02 | 8.0305853E-02 | -1.7918364E-02 | -1.689262E-03 | -8.88508E-04 | 2.186982E-03 | 1.99E-05 |
| 10 | 10.91 | -4.8234371E-02 | 2.0942104E-02 | -2.2038118E-02 | 6.875643E-03 | -1.08194E-03 | -1.6E-04 | -3.69165E-05 |
| 11 | -0.18758 | 9.8094235E-02 | -2.8585331E-02 | 2.817057E-03 | -1.36439E-05 | -3.17274E-04 | 4.17469E-05 | 3.63E-05 |
| 12 | -0.25601 | 9.8094235E-02 | -5.4404259E-02 | 2.4720551E-02 | -7.155327E-03 | 9.66985E-04 | 1.62611E-04 | -3.88E-05 |
| 13 | -0.76537 | 3.1160067E-02 | 6.679636E-03 | -4.16642E-04 | -4.32E-05 | 1.12E-05 | -8.4E-07 | 1.03E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.976 | mm | 0.0159 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.45 deg | 3.512 | mm | 0.0702 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
- The patent prints the same A4 for surfaces 11 and 12, as in 48 other lenses of this company. One
  of the two is probably a copying mistake, so rays far from the axis cannot be trusted.
