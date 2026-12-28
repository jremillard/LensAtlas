# Miniature camera lens, 6 elements, 9.9 mm, f/2.2

- lens: US10310223B2/embodiment-10
- source: US10310223B2
- example: Embodiment 10, TABLE-US-00036 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.9
- f_number: 2.2
- half_field_deg: 15.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing device and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 9.9 mm at f/2.2, with a half field of 15.8 degrees.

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
- Half field: 15.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.085 | air | stop |
| 2 | 2.829 | 1.466 | 1.535 / 55.8 | element 1, asphere |
| 3 | 91.666 | 0.327 | air | asphere |
| 4 | -9.642 | 0.434 | 1.639 / 23.3 | element 2, asphere |
| 5 | -4.259 | 0.117 | air | asphere |
| 6 | -37.487 | 0.28 | 1.66 / 20.4 | element 3, asphere |
| 7 | 3.437 | 3.057 | air | asphere |
| 8 | -30.034 | 0.741 | 1.639 / 23.3 | element 4, asphere |
| 9 | -8.153 | 0.035 | air | asphere |
| 10 | 10.003 | 0.341 | 1.544 / 55.9 | element 5, asphere |
| 11 | 125.777 | 0.181 | air | asphere |
| 12 | -6.533 | 0.35 | 1.535 / 55.8 | element 6, asphere |
| 13 | 7.759 | 0.5 | air | asphere |
| 14 | infinity | 0.25 | 1.517 / 64.2 |  |
| 15 | infinity | 1.419 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.011261 | -4.4236E-04 | 9.3935E-05 | -1.6688E-05 | -1.0338E-05 | 1.5212E-06 | 0 | 0 |
| 3 | 90 | -3.1533E-03 | 3.4924E-03 | -1.3452E-03 | 2.7691E-04 | -2.0885E-05 | 0 | 0 |
| 4 | -87.265 | -8.1415E-03 | 1.9421E-02 | -9.0688E-03 | 2.4145E-03 | -3.3085E-04 | 1.9879E-05 | 0 |
| 5 | -21.621 | 3.0204E-02 | -5.5175E-03 | 2.2667E-03 | -1.2173E-03 | 3.2569E-04 | -2.7575E-05 | 0 |
| 6 | 90 | 2.4999E-02 | -2.2801E-02 | 1.0097E-02 | -3.2826E-03 | 6.8995E-04 | -6.3017E-05 | 0 |
| 7 | -1.054 | -2.4642E-02 | 1.0609E-02 | -3.5748E-03 | 1.0413E-03 | -7.7526E-05 | 0 | 0 |
| 8 | -90 | -2.4599E-03 | -1.0512E-03 | -5.5244E-04 | 1.1862E-04 | -1.963E-05 | 0 | 0 |
| 9 | 8.4137 | -5.155E-02 | 3.5086E-02 | -1.6058E-02 | 4.5382E-03 | -7.9934E-04 | 7.3368E-05 | -2.3356E-06 |
| 10 | -90 | -8.0675E-02 | 3.3099E-02 | -1.1625E-02 | 2.2467E-03 | -2.3232E-04 | 1.2659E-05 | -1.8213E-07 |
| 11 | -90 | -3.7059E-02 | 1.5955E-02 | -2.141E-03 | -2.7761E-04 | 1.388E-04 | -1.74E-05 | 6.3379E-07 |
| 12 | 5.6752 | -4.3222E-02 | 3.0988E-02 | -7.0067E-03 | 9.3171E-04 | -7.2415E-05 | 2.8029E-06 | -2.5627E-08 |
| 13 | -27.586 | -3.5597E-02 | 1.2841E-02 | -3.11E-03 | 4.3647E-04 | -2.9532E-05 | 1.9478E-06 | -1.6909E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.9 | mm | 0.051 | printed | TABLE-US-00036 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.43 | mm | 0.0434 | printed | TABLE-US-00036 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 11.58 | mm | 0.0926 | printed | TABLE-US-00036 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.76 | mm | 0.0381 | printed | TABLE-US-00036 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 17.29 | mm | 0.138 | printed | TABLE-US-00036 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 19.97 | mm | 0.16 | printed | TABLE-US-00036 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -6.57 | mm | 0.0526 | printed | TABLE-US-00036 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
