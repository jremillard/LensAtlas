# Miniature camera lens, 6 elements, 4.066 mm, f/2.2

- lens: US10935757B2/embodiment-1
- source: US10935757B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.066
- f_number: 2.2
- half_field_deg: 44.19
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.066 mm at f/2.2, with a half field of
44.19 degrees.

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
- Half field: 44.185 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.16 | air | stop in the patent, stop |
| 2 | 2.029 | 0.418 | 1.545 / 55.93 | 1 in the patent, element 1, asphere |
| 3 | 7.258 | 0.03 | air | 2 in the patent, asphere |
| 4 | 3.701 | 0.217 | 1.64 / 23.529 | 3 in the patent, element 2, asphere |
| 5 | 3.183 | 0.345 | air | 4 in the patent, asphere |
| 6 | -4.257 | 0.21 | 1.923 / 18.897 | 5 in the patent, element 3, asphere |
| 7 | -11.445 | 0.09 | air | 6 in the patent, asphere |
| 8 | 5.569 | 0.489 | 1.535 / 56.093 | 7 in the patent, element 4, asphere |
| 9 | -13.256 | 0.836 | air | 8 in the patent, asphere |
| 10 | -56.837 | 0.62 | 1.729 / 54.68 | 9 in the patent, element 5, asphere |
| 11 | -1.828 | 0.64 | air | 10 in the patent, asphere |
| 12 | -1.359 | 0.25 | 1.535 / 56.093 | 11 in the patent, element 6, asphere |
| 13 | 4.915 | 0.374 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.517 / 64.167 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.24872 | 3.4137E-03 | 8.5114E-03 | -2.1118E-02 | 1.6463E-02 | 2.643E-04 | -1.2962E-02 | 1.275E-02 |
| 3 | -140 | -2.2048E-02 | 2.8086E-03 | 1.6018E-02 | 6.921E-03 | 4.3489E-04 | -3.1904E-03 | 1.1059E-02 |
| 4 | -25.66 | -3.8694E-02 | -1.3708E-02 | 1.7309E-02 | 3.0694E-02 | 4.4824E-03 | -1.0154E-02 | -1.4271E-03 |
| 5 | -0.56402 | -5.2935E-02 | -3.5199E-02 | 2.548E-03 | 1.2604E-02 | -7.1994E-03 | -4.5014E-03 | 1.1613E-02 |
| 6 | 13.411 | 2.4863E-03 | -1.635E-02 | 4.094E-04 | 1.5082E-03 | -1.0054E-02 | 1.9003E-03 | 2.1659E-02 |
| 7 | 80.701 | -4.6826E-02 | 5.2591E-02 | 9.0952E-03 | -1.9244E-02 | 6.8256E-03 | -2.0426E-03 | 2.475E-03 |
| 8 | -88.101 | -9.5054E-02 | 4.0524E-02 | 8.7623E-04 | -6.5478E-04 | -2.3738E-04 | -3.2044E-04 | -3.8275E-04 |
| 9 | 72.089 | -6.2784E-02 | -1.2839E-03 | -6.0559E-03 | 5.0071E-03 | 1.8392E-05 | -2.9736E-04 | 3.4478E-04 |
| 10 | 0 | -3.0185E-02 | 1.0623E-02 | -2.8496E-03 | -5.7114E-05 | 4.2101E-05 | 2.3546E-05 | -3.6283E-06 |
| 11 | -0.58709 | 2.3527E-02 | 5.3912E-03 | -5.3417E-04 | 1.7679E-04 | -3.5476E-05 | -3.3589E-06 | 8.4431E-07 |
| 12 | -3.2348 | -1.757E-02 | 4.5921E-03 | 1.4147E-04 | -5.587E-05 | -6.1889E-06 | 1.3555E-06 | -6.0365E-08 |
| 13 | 1.265 | -3.156E-02 | 3.4181E-03 | -3.1124E-04 | 2.5676E-05 | -6.2541E-06 | 6.9343E-07 | -2.7071E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.066 | mm | 0.0163 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
