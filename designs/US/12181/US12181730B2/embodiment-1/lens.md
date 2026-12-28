# Telephoto lens, 5 elements, 11.89 mm, f/2.55

- lens: US12181730B2/embodiment-1
- source: US12181730B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.89
- f_number: 2.55
- half_field_deg: 10.8
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens system,
imaging apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 11.89 mm at f/2.55, with a half field of 10.8 degrees.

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
| 1 | 3.602 | 1.648 | 1.534 / 55.9 | element 1, asphere |
| 2 | -7.91 | 0.074 | air | asphere |
| 3 | 100 | 0.511 | 1.584 / 30.2 | element 2, asphere |
| 4 | 2.169 | 0.612 | air | asphere |
| 5 | infinity | 0.104 | air | stop |
| 6 | -37.408 | 0.958 | 1.548 / 46 | element 3, asphere |
| 7 | -4.939 | 0.1 | air | asphere |
| 8 | 11.211 | 0.495 | 1.686 / 18.4 | element 4, asphere |
| 9 | 10.577 | 0.078 | air | asphere |
| 10 | infinity | -0.048 | air |  |
| 11 | 1.825 | 0.412 | 1.642 / 22.5 | element 5, asphere |
| 12 | 1.652 | 1.68 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 5.651 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.28903 | -1.0557E-03 | -8.8509E-06 | -1.848E-05 | -4.4033E-06 | 0 | 0 | 0 |
| 2 | 0 | 1.4272E-02 | -3.2261E-03 | 4.9003E-04 | -2.1556E-05 | -2.1151E-06 | 0 | 0 |
| 3 | -90 | -2.8952E-02 | 7.2951E-03 | -8.0645E-04 | 5.3246E-05 | -5.2081E-06 | 1.8079E-07 | 0 |
| 4 | -0.60336 | -3.8479E-02 | 1.7085E-03 | 2.0215E-03 | -7.7949E-04 | 1.6649E-04 | -1.6434E-05 | 0 |
| 6 | 0 | 3.3615E-02 | -1.734E-02 | 5.0312E-03 | -1.0841E-03 | 2.357E-04 | -2.3575E-05 | 0 |
| 7 | -2.1364 | 3.4385E-02 | -2.4925E-02 | 1.1937E-02 | -3.7374E-03 | 6.9177E-04 | -5.3702E-05 | 0 |
| 8 | 28.35 | 3.7909E-02 | -3.4375E-02 | 1.6042E-02 | -4.8894E-03 | 6.1588E-04 | 3.5172E-06 | -7.2756E-06 |
| 9 | 27.343 | -1.5341E-02 | -1.1782E-02 | 8.2725E-03 | -3.732E-03 | 7.4613E-04 | -4.5559E-05 | -3.4236E-06 |
| 11 | -0.36697 | -1.0585E-01 | -4.0617E-03 | 8.95E-03 | -2.9114E-03 | 4.0367E-04 | 8.3419E-06 | -6.1353E-06 |
| 12 | -1.0849 | -6.9426E-02 | -6.9548E-03 | 1.3537E-02 | -5.0652E-03 | 9.2974E-04 | -7.167E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.89 | mm | 0.0476 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.88 | mm | 0.039 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.8 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.28 | mm | 0.0822 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -399.54 | mm | 3.2 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -392.66 | mm | 3.14 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
