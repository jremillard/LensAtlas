# Miniature camera lens, 5 elements, 2.87 mm, f/2.6

- lens: USRE46747E/embodiment-4
- source: USRE46747E
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.87
- f_number: 2.6
- half_field_deg: 37.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing system". It
has 5 elements and 10 aspheric surfaces. The focal length is 2.87 mm at f/2.6, with a half field of
37.7 degrees.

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
- Half field: 37.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.11452 | 0.437 | 1.544 / 55.9 | element 1, asphere |
| 2 | 5.1654 | 0.03 | air | asphere |
| 3 | infinity | 0.052 | air | stop |
| 4 | 3.7948 | 0.23 | 1.634 / 23.8 | element 2, asphere |
| 5 | 1.53985 | 0.137 | air | asphere |
| 6 | 5.9637 | 0.335 | 1.544 / 55.9 | element 3, asphere |
| 7 | -3.406 | 0.339 | air | asphere |
| 8 | -1.0778 | 0.316 | 1.634 / 23.8 | element 4, asphere |
| 9 | -1.39374 | 0.098 | air | asphere |
| 10 | 1.40786 | 0.626 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.95925 | 0.4 | air | asphere |
| 12 | infinity | 0.2 | 1.516 / 64.1 |  |
| 13 | infinity | 0.253 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.161279 | -1.53435E-02 | 1.13129E-01 | -6.60537E-01 | 1.63677E+00 | -2.11418E+00 | 6.59149E-01 | 0 |
| 2 | -31.4814 | -3.57102E-01 | 8.64537E-01 | -1.01259E+00 | 3.18301E-01 | -4.24485E-01 | -1.6183E-01 | 0 |
| 4 | 3 | -6.60714E-01 | 1.74149E+00 | -1.45754E+00 | -5.04256E-01 | -4.21846E-01 | 2.70835E-01 | 0 |
| 5 | -6.34695 | -2.08486E-01 | 1.41973E+00 | -1.55368E+00 | 8.23901E-01 | -1.72997E-01 | 1.92076E-01 | 0 |
| 6 | -30 | -1.35553E-01 | 3.27963E-02 | 1.16148E+00 | -7.76417E-01 | -3.03822E+00 | 5.86313E+00 | -3.70015E+00 |
| 7 | -18.6859 | -3.15658E-02 | -4.49228E-01 | 1.023E+00 | -4.79755E-02 | 2.07706E-02 | -7.69161E-01 | 0 |
| 8 | -8.00378 | 9.47128E-02 | -1.37174E+00 | 2.03618E+00 | -1.0171E+00 | 1.96202E-01 | -1.66874E-01 | -1.13257E-01 |
| 9 | 0.0207442 | 2.17568E-01 | -4.34101E-01 | 1.49949E-01 | 3.9452E-01 | -9.53889E-02 | -3.22708E-01 | 1.59175E-01 |
| 10 | -14.6002 | -3.47865E-01 | 1.86086E-01 | -5.32172E-02 | 9.23622E-03 | 4.93759E-03 | -3.18512E-03 | 4.72235E-04 |
| 11 | -6.42227 | -1.48268E-01 | 8.08642E-02 | -3.5687E-02 | 1.02191E-02 | -2.22584E-03 | 2.67199E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.87 | mm | 0.0115 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.52 | mm | 0.0202 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.26 | mm | 0.0341 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.03 | mm | 0.0322 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -12.26 | mm | 0.0981 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -10.96 | mm | 0.0877 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
