# Telephoto lens, 5 elements, 17.3 mm, f/2.8

- lens: US12443014B2/embodiment-1
- source: US12443014B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.3
- f_number: 2.8
- half_field_deg: 7.9
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Imaging system lens assembly,
imaging apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 17.3 mm at f/2.8, with a half field of 7.9 degrees.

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
- Half field: 7.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.6 | air | stop |
| 2 | 8.4021 | 1.093 | 1.544 / 56 | element 1, asphere |
| 3 | -34.8507 | 0.067 | air | asphere |
| 4 | 6.5893 | 1.05 | 1.544 / 56 | element 2, asphere |
| 5 | -57.9615 | 0.178 | air | asphere |
| 6 | -19.3312 | 0.679 | 1.53 / 55.8 | element 3, asphere |
| 7 | -30.3616 | 0.189 | air | asphere |
| 8 | -450.8252 | 0.777 | 1.639 / 23.5 | element 4, asphere |
| 9 | 2.5371 | 0.251 | air | asphere |
| 10 | 5.4294 | 0.789 | 1.68 / 18.2 | element 5, asphere |
| 11 | 25.1276 | 0.748 | air | asphere |
| 12 | infinity | 0.727 | air |  |
| 13 | infinity | 12.299 | 1.517 / 64.2 |  |
| 14 | infinity | 0.81 | air |  |
| 15 | infinity | 0.21 | 1.516 / 64.1 |  |
| 16 | infinity | 0.043 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.603015 | 1.9955E-04 | -7.1617E-05 | 4.81589E-06 | 4.38661E-07 | 0 | 0 | 0 |
| 3 | 51.1994 | 2.21309E-04 | -2.48676E-05 | 5.4035E-06 | 4.94603E-07 | 2.6543E-08 | -4.57406E-09 | 0 |
| 4 | -4.91976 | 9.61698E-04 | -4.84213E-05 | 1.47911E-05 | -3.44284E-06 | 8.10809E-08 | 6.65464E-08 | -6.84592E-09 |
| 5 | 88.8545 | 9.74953E-05 | 1.00712E-04 | -2.94105E-06 | 1.79544E-07 | -8.38243E-08 | 0 | 0 |
| 6 | -52.0508 | 1.75034E-03 | 1.16352E-05 | -2.17948E-05 | -2.16251E-07 | -6.75135E-10 | 2.82029E-08 | 0 |
| 7 | 92.3891 | 3.61354E-03 | -4.06615E-04 | 1.44453E-04 | -6.10425E-05 | 9.18201E-06 | -2.17113E-07 | -2.81023E-08 |
| 8 | 31.0921 | -1.32356E-02 | 2.2316E-03 | 2.22721E-04 | -1.28744E-04 | 1.76965E-05 | -7.19454E-07 | -1.65376E-08 |
| 9 | -0.725164 | -9.60889E-03 | 7.41337E-04 | -3.6629E-04 | 1.76817E-04 | -1.41336E-05 | -5.61918E-06 | 7.81769E-07 |
| 10 | 3.09538 | 1.79876E-02 | -1.78074E-03 | -5.94565E-04 | 2.627E-04 | -2.9809E-05 | 1.03393E-07 | 4.97472E-08 |
| 11 | -55.0342 | 1.38781E-02 | 4.5998E-04 | 1.07593E-04 | -4.84404E-05 | -7.41058E-06 | 1.01763E-05 | -1.49522E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.3 | mm | 0.0692 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 12.56 | mm | 0.1 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 10.94 | mm | 0.0875 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -102.53 | mm | 0.82 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.95 | mm | 0.0316 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 10.02 | mm | 0.0802 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
