# Miniature camera lens, 5 elements, 2.96 mm, f/1.85

- lens: US8717687B2/embodiment-7
- source: US8717687B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.96
- f_number: 1.85
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image lens assembly". It has
5 elements and 10 aspheric surfaces. The focal length is 2.96 mm at f/1.85, with a half field of
37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.165 | air | stop |
| 2 | 1.71315 | 0.463 | 1.544 / 55.9 | element 1, asphere |
| 3 | 5.2422 | 0.246 | air | asphere |
| 4 | 3.9948 | 0.25 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.75542 | 0.158 | air | asphere |
| 6 | 2.4541 | 0.552 | 1.544 / 55.9 | element 3, asphere |
| 7 | 5.0549 | -0.05 | air | asphere |
| 8 | infinity | 0.28 | air |  |
| 9 | 5.5216 | 0.659 | 1.544 / 55.9 | element 4, asphere |
| 10 | -0.63449 | 0.101 | air | asphere |
| 11 | -2.65979 | 0.3 | 1.544 / 55.9 | element 5, asphere |
| 12 | 0.72564 | 0.5 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.466 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.669402 | -4.30745E-02 | 1.52318E-01 | -5.42069E-01 | 6.83685E-01 | -2.10593E-01 | -3.04361E-01 | -4.31573E-06 |
| 3 | 1.49374 | -1.0662E-01 | -2.70935E-02 | 6.78139E-02 | -6.67781E-01 | 8.08653E-01 | -4.22779E-01 | 8.67278E-07 |
| 4 | -0.697816 | -4.43798E-01 | 2.39182E-01 | -5.56497E-01 | 4.9771E-01 | -8.01276E-01 | 7.42171E-01 | -1.06213E-03 |
| 5 | -9.04691 | -2.19042E-01 | 2.16119E-01 | -3.19471E-01 | 1.17582E-01 | 1.04335E-01 | -8.532E-02 | 2.11128E-02 |
| 6 | -26.7634 | 7.30533E-02 | -3.38943E-02 | 1.04025E-02 | 7.3215E-03 | -6.73669E-02 | 6.6412E-02 | -2.59997E-02 |
| 7 | -19.8788 | -2.23201E-01 | 3.1898E-01 | -4.20751E-01 | 2.74685E-01 | -3.68853E-02 | -5.89844E-02 | 2.20257E-02 |
| 9 | 18.5416 | -2.69415E-01 | 3.83592E-01 | -4.01329E-01 | 2.20166E-01 | -7.70003E-02 | 6.27217E-03 | 0 |
| 10 | -4.18036 | -1.20586E-01 | 1.68423E-01 | -4.99316E-02 | 4.91107E-03 | -7.46078E-04 | 7.79281E-05 | 0 |
| 11 | -47.3117 | -7.005E-02 | -3.84554E-02 | 2.8617E-02 | -7.02604E-03 | 4.85138E-03 | -1.3203E-03 | 0 |
| 12 | -6.92098 | -9.2735E-02 | 3.21837E-02 | -1.03832E-02 | 1.85839E-03 | -1.70501E-04 | 6.16966E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.96 | mm | 0.0118 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.47 | mm | 0.0358 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.12 | mm | 0.041 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.16 | mm | 0.0653 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.09 | mm | 0.00872 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.02 | mm | 0.00816 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
