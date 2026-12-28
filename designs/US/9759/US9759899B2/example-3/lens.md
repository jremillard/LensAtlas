# Camera lens, 17 elements, 8.182 mm, f/1.26

- lens: US9759899B2/example-3
- source: US9759899B2
- example: Example 3, TABLE-US-00007 in text.md
- type: camera lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.182
- f_number: 1.26
- half_field_deg: 28
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 17
elements with spherical surfaces only. The focal length is 8.182 mm at f/1.26, with a half field of
28 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.66603 | 1.6 | 2.001 / 25.46 | element 1 |
| 2 | 44.02708 | 8.5455 | 1.595 / 67.73 | element 2 |
| 3 | -366.6782 | 0.01 | air |  |
| 4 | 41.66604 | 5.5001 | 1.497 / 81.61 | element 3 |
| 5 | 128.13582 | 0.885 | air |  |
| 6 | infinity | 0.8 | 2.001 / 29.13 | element 4 |
| 7 | 16.70874 | 4.0043 | air |  |
| 8 | -60.43157 | 0.81 | 1.613 / 44.27 | element 5 |
| 9 | 18.98652 | 4.1364 | 2.104 / 17.02 | element 6 |
| 10 | -601.85497 | 0.7505 | air |  |
| 11 | -56.29797 | 0.7501 | 2.104 / 17.02 | element 7 |
| 12 | infinity | 32.664 | air |  |
| 13 | -24.42216 | 0.7598 | 1.541 / 47.2 | element 8 |
| 14 | 41.35198 | 1.5777 | 2.003 / 19.32 | element 9 |
| 15 | 81.97129 | 5.51 | air |  |
| 16 | -81.03389 | 3.0109 | 1.9 / 37.37 | element 10 |
| 17 | -22.38757 | 1 | air |  |
| 18 | infinity | 2.5 | air | stop |
| 19 | 25.00013 | 2.8689 | 1.497 / 81.61 | element 11 |
| 20 | 110.9665 | 0.1 | air |  |
| 21 | 18.38614 | 5.0002 | 1.538 / 74.7 | element 12 |
| 22 | -75.37886 | 0.9622 | air |  |
| 23 | -26.86358 | 1 | 1.923 / 18.9 | element 13 |
| 24 | 86.79343 | 7.5002 | air |  |
| 25 | -141.35753 | 3.0323 | 2.003 / 19.32 | element 14 |
| 26 | -23.67975 | 0.1 | air |  |
| 27 | infinity | 1 | 1.752 / 25.05 | element 15 |
| 28 | 13.88882 | 2.3808 | air |  |
| 29 | 43.61778 | 2.5001 | 1.697 / 55.53 | element 16 |
| 30 | -43.61847 | 0.1 | air |  |
| 31 | 17.91587 | 2.8817 | 1.497 / 81.61 | element 17 |
| 32 | infinity | 0 | air |  |
| 33 | infinity | 4 | 1.516 / 64.05 |  |
| 34 | infinity | 10.051874 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.182 | mm | 0.0327 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
