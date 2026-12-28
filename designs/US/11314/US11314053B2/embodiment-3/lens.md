# Miniature camera lens, 6 elements, 3.77 mm, f/2.02

- lens: US11314053B2/embodiment-3
- source: US11314053B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.77
- f_number: 2.02
- half_field_deg: 40.52
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.77 mm at f/2.02, with a half field of
40.52 degrees.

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
- Half field: 40.52 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.06 | air | stop in the patent, stop |
| 2 | 2.192 | 0.387 | 1.5449 / 55.93 | 1 in the patent, element 1, asphere |
| 3 | -16.685 | 0.02 | air | 2 in the patent, asphere |
| 4 | -20.556 | 0.623 | 1.5449 / 55.93 | 3 in the patent, element 2, asphere |
| 5 | -16.956 | 0.063 | air | 4 in the patent, asphere |
| 6 | 3.014 | 0.215 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 1.927 | 0.363 | air | 6 in the patent, asphere |
| 8 | 14.888 | 0.292 | 1.651 / 21.51 | 7 in the patent, element 4, asphere |
| 9 | 6.499 | 0.274 | air | 8 in the patent, asphere |
| 10 | -7.859 | 0.63 | 1.5449 / 55.93 | 9 in the patent, element 5, asphere |
| 11 | -1.142 | 0.505 | air | 10 in the patent, asphere |
| 12 | -7.908 | 0.364 | 1.5449 / 55.93 | 11 in the patent, element 6, asphere |
| 13 | 1.524 | 0.757 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.16816 | -4.7569E-02 | -1.0498E-01 | 5.9358E-02 | 1.3687E-01 | -5.8322E-01 | 6.7866E-01 | -2.5549E-01 |
| 3 | 0 | 7.2879E-03 | 5.4636E-04 | -6.3788E-02 | 4.2598E-02 | -3.2061E-04 | 0 | 0 |
| 4 | 0 | 1.0831E-01 | 3.33E-02 | -1.9722E-02 | 4.8568E-03 | 9.3282E-03 | -1.7082E-02 | 7.2346E-03 |
| 5 | 0 | -1.4515E-02 | -4.484E-02 | 2.1429E-02 | 0 | 0 | 0 | 0 |
| 6 | 0 | -1.6246E-01 | -6.7827E-03 | 8.6707E-03 | 1.3254E-02 | 3.322E-03 | 1.7936E-02 | -1.4772E-02 |
| 7 | -6.9957 | -9.1612E-03 | -2.6936E-02 | 4.6775E-02 | -7.6213E-03 | -3.9302E-03 | 3.6271E-03 | 4.9612E-04 |
| 8 | 0 | -1.6831E-01 | 8.3309E-02 | 1.0342E-02 | -2.3721E-02 | -9.0316E-03 | 1.8781E-02 | -8.7511E-03 |
| 9 | 0 | -1.8217E-01 | 4.8784E-02 | 2.835E-03 | -3.5854E-03 | -2.9053E-03 | 1.02E-03 | 4.8548E-04 |
| 10 | -93.55 | -6.2203E-02 | -4.0898E-02 | 2.17E-02 | 5.2846E-04 | -4.843E-03 | -5.0503E-04 | 9.0094E-04 |
| 11 | -3.4873 | -6.7338E-02 | 2.4168E-02 | -1.9796E-03 | -1.4474E-03 | 4.8896E-04 | 3.4881E-04 | -1.4343E-04 |
| 12 | 0 | -3.3157E-02 | 8.2793E-03 | -6.6202E-04 | 2.9737E-05 | -1.3834E-06 | -9.6213E-08 | 1.6389E-08 |
| 13 | -8.6508 | -3.4265E-02 | 5.9839E-03 | -7.9561E-04 | 3.5954E-05 | -2.7104E-07 | -6.6674E-08 | 1.524E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.77 | mm | 0.0151 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.52 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
