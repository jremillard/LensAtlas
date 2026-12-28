# Telephoto lens, 5 elements, 11.91 mm, f/2.65

- lens: US12181730B2/embodiment-8
- source: US12181730B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: telephoto lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.91
- f_number: 2.65
- half_field_deg: 10.8
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens system,
imaging apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 11.91 mm at f/2.65, with a half field of 10.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.961 | 2.033 | 1.544 / 56 | element 1, asphere |
| 2 | -6.16 | 0.058 | air | asphere |
| 3 | 17.431 | 0.554 | 1.575 / 32.1 | element 2, asphere |
| 4 | 2.828 | 0.341 | air | asphere |
| 5 | infinity | 0.239 | air | stop |
| 6 | -4.318 | 0.653 | 1.566 / 37.4 | element 3, asphere |
| 7 | -6.378 | 1.263 | air | asphere |
| 8 | 4.524 | 1.49 | 1.544 / 56 | element 4, asphere |
| 9 | 28.246 | 0.217 | air | asphere |
| 10 | infinity | -0.173 | air |  |
| 11 | 2.341 | 0.538 | 1.544 / 56 | element 5, asphere |
| 12 | 1.79 | 1.68 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 4.395 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.2097 | -5.6927E-04 | -1.3491E-04 | -3.5116E-07 | -3.7078E-06 | 0 | 0 | 0 |
| 2 | 0 | 1.0332E-02 | -8.4497E-04 | -3.2973E-04 | 7.5742E-05 | -4.764E-06 | 0 | 0 |
| 3 | -79.831 | -3.2838E-02 | 1.2478E-02 | -3.3249E-03 | 5.0913E-04 | -3.489E-05 | 6.104E-07 | 0 |
| 4 | -0.71938 | -5.6921E-02 | 1.7599E-02 | -4.4376E-03 | 1.0187E-03 | -1.8902E-04 | 1.7025E-05 | 0 |
| 6 | 0 | 2.1525E-02 | -4.6745E-04 | -5.016E-04 | 3.6191E-04 | -1.2059E-04 | 1.3519E-05 | 0 |
| 7 | -15.919 | 1.2423E-02 | 2.2673E-04 | -6.8643E-04 | 1.7051E-04 | -2.0935E-05 | 9.0723E-07 | 0 |
| 8 | 2.7854 | 4.8475E-03 | -5.5975E-03 | 1.3182E-03 | -3.5455E-04 | 5.8574E-05 | -4.2658E-06 | -4.714E-07 |
| 9 | 0 | -1.9099E-02 | 6.5579E-03 | -3.0939E-03 | 1.197E-03 | -2.864E-04 | 2.4865E-05 | 0 |
| 11 | 0.14988 | -8.0298E-02 | 4.0774E-03 | 1.751E-03 | 2.758E-04 | -5.5274E-04 | 1.4192E-04 | -1.308E-05 |
| 12 | -1.0434 | -5.1709E-02 | -3.2764E-03 | 1.0286E-02 | -4.5824E-03 | 9.501E-04 | -8.079E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.91 | mm | 0.0476 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.4 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.95 | mm | 0.0476 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -26.67 | mm | 0.213 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 9.69 | mm | 0.0775 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -21.31 | mm | 0.17 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
