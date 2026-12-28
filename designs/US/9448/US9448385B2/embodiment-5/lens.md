# Miniature camera lens, 6 elements, 4.11 mm, f/2.05

- lens: US9448385B2/embodiment-5
- source: US9448385B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.11
- f_number: 2.05
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens assembly".
It has 6 elements and 12 aspheric surfaces. The focal length is 4.11 mm at f/2.05, with a half field
of 38 degrees.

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
- Half field: 38.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.349 | air | stop |
| 2 | 1.469 | 0.577 | 1.544 / 55.9 | element 1, asphere |
| 3 | 9.252 | 0.028 | air | asphere |
| 4 | infinity | 0.03 | air |  |
| 5 | -14.129 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 6 | 6.786 | 0.348 | air | asphere |
| 7 | 10.104 | 0.349 | 1.64 / 23.3 | element 3, asphere |
| 8 | 14.808 | 0.47 | air | asphere |
| 9 | -2.483 | 0.471 | 1.544 / 55.9 | element 4, asphere |
| 10 | -1.626 | 0.056 | air | asphere |
| 11 | 1.971 | 0.3 | 1.64 / 23.3 | element 5, asphere |
| 12 | 1.658 | 0.518 | air | asphere |
| 13 | 5.605 | 0.4 | 1.544 / 55.9 | element 6, asphere |
| 14 | 1.863 | 0.3 | air | asphere |
| 15 | infinity | 0.175 | 1.517 / 64.2 |  |
| 16 | infinity | 0.481 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.18148 | -1.5552E-02 | 6.883E-02 | -2.1397E-01 | 2.8715E-01 | -1.6495E-01 | 0 | 0 |
| 3 | 12.867 | -1.0704E-01 | 1.0362E-02 | 3.594E-01 | -6.9572E-01 | 5.2375E-01 | -1.5437E-01 | 0 |
| 5 | -90 | -1.0612E-01 | 1.8141E-01 | 2.3677E-01 | -7.9521E-01 | 7.7702E-01 | -2.3796E-01 | 0 |
| 6 | -25.675 | -1.9819E-02 | 2.1235E-01 | -1.6148E-01 | 3.2473E-02 | -1.4009E-02 | 1.0642E-01 | 0 |
| 7 | -89.994 | -1.6385E-01 | 1.3267E-01 | -9.3131E-01 | 2.5726E+00 | -4.0399E+00 | 3.2486E+00 | -9.9216E-01 |
| 8 | -16.435 | -1.2545E-01 | 1.665E-01 | -6.9014E-01 | 1.3326E+00 | -1.4304E+00 | 8.1326E-01 | -1.7643E-01 |
| 9 | -2.7374 | 5.2244E-02 | -1.9742E-02 | -1.4118E-02 | 1.2518E-02 | -2.179E-03 | 0 | 0 |
| 10 | -1.8467 | -9.0721E-03 | 4.8002E-02 | -7.8975E-02 | 9.4245E-02 | -5.1702E-02 | 1.2639E-02 | -1.1375E-03 |
| 11 | -7.3605 | -9.743E-02 | 2.3597E-02 | -1.6046E-02 | 3.7155E-03 | -2.5343E-04 | 0 | 0 |
| 12 | -7.2304 | -9.0611E-02 | 2.2509E-02 | -6.0443E-03 | -1.0453E-03 | 1.2475E-03 | -2.8291E-04 | 2.0154E-05 |
| 13 | -90 | -2.9819E-01 | 1.3112E-01 | -1.5472E-02 | -4.5029E-03 | 1.7984E-03 | -2.3574E-04 | 1.0823E-05 |
| 14 | -10.459 | -1.8506E-01 | 9.7934E-02 | -3.8677E-02 | 1.1406E-02 | -2.2323E-03 | 2.4604E-04 | -1.1382E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.11 | mm | 0.0164 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.13 | mm | 0.025 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.13 | mm | 0.057 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 48.31 | mm | 0.386 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.25 | mm | 0.058 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -26.15 | mm | 0.209 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.33 | mm | 0.0426 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
