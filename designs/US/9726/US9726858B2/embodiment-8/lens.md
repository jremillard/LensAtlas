# Miniature camera lens, 6 elements, 8.22 mm, f/2.65

- lens: US9726858B2/embodiment-8
- source: US9726858B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.22
- f_number: 2.65
- half_field_deg: 19.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing device and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 8.22 mm at f/2.65, with a half field of 19.5 degrees.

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
- Half field: 19.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.084 | 1.161 | 1.544 / 55.9 | element 1, asphere |
| 2 | -10.017 | 0.035 | air | asphere |
| 3 | infinity | 0.037 | air | stop |
| 4 | 29.503 | 0.403 | 1.639 / 23.5 | element 2, asphere |
| 5 | 3.147 | 0.476 | air | asphere |
| 6 | 66.502 | 0.369 | 1.544 / 55.9 | element 3, asphere |
| 7 | 5.999 | 1.005 | air | asphere |
| 8 | -32.395 | 0.89 | 1.514 / 56.8 | element 4, asphere |
| 9 | -15.794 | 0.654 | air | asphere |
| 10 | -10.305 | 0.538 | 1.65 / 21.4 | element 5, asphere |
| 11 | -5.035 | 0.287 | air | asphere |
| 12 | -3.266 | 0.454 | 1.535 / 55.7 | element 6, asphere |
| 13 | -24.977 | 0.6 | air | asphere |
| 14 | infinity | 0.28 | 1.517 / 64.2 |  |
| 15 | infinity | 0.513 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.14948 | 5.0546E-03 | -2.3207E-03 | 4.7375E-03 | -2.8541E-03 | 6.875E-04 | 0 |
| 2 | -32.92 | 1.2545E-03 | 2.4069E-02 | -2.0502E-02 | 1.1152E-02 | -2.302E-03 | 0 |
| 4 | -54.431 | -4.4524E-02 | 6.6924E-02 | -3.8033E-02 | 1.8586E-02 | -4.8195E-03 | 0 |
| 5 | 0.43644 | -4.8297E-02 | 9.0658E-02 | -5.4503E-02 | 5.961E-02 | -2.2811E-02 | 0 |
| 6 | 72.256 | 3.2461E-02 | 2.7135E-02 | 2.772E-03 | 2.3807E-03 | -3.8536E-03 | 0 |
| 7 | 18.014 | 4.3267E-02 | 2.9822E-02 | -3.508E-02 | 2.6032E-02 | -9.6263E-03 | 0 |
| 8 | -65.135 | 3.2821E-03 | 2.3665E-03 | -3.2968E-04 | -1.9637E-05 | 0 | 0 |
| 9 | 8.0905 | 1.6914E-03 | 1.1639E-03 | 3.5613E-04 | -9.7043E-06 | 0 | 0 |
| 10 | 23.301 | 1.9234E-02 | -2.536E-02 | 8.7462E-03 | -1.7264E-03 | 1.8181E-04 | -5.8729E-07 |
| 11 | -20.741 | 4.7222E-03 | -2.6174E-02 | 1.0374E-02 | -2.0701E-03 | 1.7627E-04 | -1.115E-07 |
| 12 | -17.252 | -1.3404E-01 | 7.1202E-02 | -1.8493E-02 | 2.3822E-03 | -1.1652E-04 | 1.2989E-07 |
| 13 | 37.102 | -9.66E-02 | 5.299E-02 | -1.427E-02 | 2.092E-03 | -1.6468E-04 | 5.5464E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.22 | mm | 0.0329 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.28 | mm | 0.0262 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.55 | mm | 0.0444 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -12.14 | mm | 0.0971 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 58.94 | mm | 0.472 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 14.57 | mm | 0.117 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -7.08 | mm | 0.0566 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
