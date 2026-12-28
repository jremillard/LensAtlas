# Miniature camera lens, 6 elements, 6.55 mm, f/2.44

- lens: US10782505B2/embodiment-2
- source: US10782505B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.55
- f_number: 2.44
- half_field_deg: 19
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly,
imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 6.55 mm at f/2.44, with a half field of 19 degrees.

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
- Half field: 19.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.789 | 0.672 | 1.545 / 56 | element 1, asphere |
| 2 | 10.48 | 0.205 | air | asphere |
| 3 | infinity | -0.091 | air | stop |
| 4 | 7.707 | 0.296 | 1.545 / 56 | element 2, asphere |
| 5 | 31.073 | 0.037 | air | asphere |
| 6 | 5.915 | 0.218 | 1.669 / 19.5 | element 3, asphere |
| 7 | 2.588 | 1.394 | air | asphere |
| 8 | -24.84 | 0.237 | 1.544 / 56 | element 4, asphere |
| 9 | 8.803 | 0.751 | air | asphere |
| 10 | -5.259 | 0.633 | 1.639 / 23.2 | element 5, asphere |
| 11 | -2.154 | 0.04 | air | asphere |
| 12 | -2.276 | 0.284 | 1.544 / 56 | element 6, asphere |
| 13 | 41.336 | 0.284 | air | asphere |
| 14 | infinity | 0.104 | 1.517 / 64.2 |  |
| 15 | infinity | 0.757 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.3759 | 6.3586E-03 | -5.237E-03 | 7.3474E-03 | -4.3648E-03 | 7.9774E-04 | 0 | 0 |
| 2 | -5.7703 | -4.5684E-04 | -4.6376E-04 | -1.1908E-04 | 1.284E-04 | 1.3641E-04 | 0 | 0 |
| 4 | 3.7692 | 1.2632E-04 | 1.1715E-04 | -1.4386E-04 | -3.2197E-04 | -2.9461E-04 | 0 | 0 |
| 5 | 90 | -1.8577E-01 | 5.1008E-01 | -6.5874E-01 | 4.6001E-01 | -1.7305E-01 | 2.7423E-02 | 0 |
| 6 | -61.72 | -1.894E-01 | 6.0594E-01 | -8.1854E-01 | 6.2351E-01 | -2.5961E-01 | 4.6611E-02 | 0 |
| 7 | -35.453 | 1.7341E-01 | -1.5408E-01 | 2.231E-01 | -1.7087E-01 | 6.0324E-02 | 0 | 0 |
| 8 | 2.6611 | -2.9814E-03 | -6.528E-02 | 2.5433E-01 | -3.0953E-01 | 1.6581E-01 | -3.6991E-02 | 0 |
| 9 | 30.245 | 1.4709E-02 | -5.6375E-02 | 2.1187E-01 | -1.9289E-01 | 7.5884E-02 | -1.2237E-02 | 0 |
| 10 | 13.078 | -3.5722E-02 | -4.0305E-02 | -8.7259E-02 | 1.4148E-01 | -8.2515E-02 | 1.8596E-02 | 0 |
| 11 | 0.58196 | 1.4196E-02 | -7.3757E-02 | 3.8755E-02 | -1.7804E-04 | -9.287E-03 | 2.8627E-03 | 0 |
| 12 | -8.0952 | -2.0545E-01 | 2.0829E-01 | -8.722E-02 | -1.0173E-02 | 1.9617E-02 | -5.4955E-03 | 4.9248E-04 |
| 13 | -26.636 | -1.775E-01 | 2.1105E-01 | -1.4769E-01 | 5.7728E-02 | -1.3096E-02 | 1.577E-03 | -7.6817E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.55 | mm | 0.0262 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.86 | mm | 0.0309 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 18.74 | mm | 0.15 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.06 | mm | 0.0565 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -11.92 | mm | 0.0954 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.29 | mm | 0.0423 | printed | TABLE-US-00004 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.96 | mm | 0.0317 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
