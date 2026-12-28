# Miniature camera lens, 6 elements, 3.77 mm, f/1.69

- lens: US10241305B2/embodiment-6
- source: US10241305B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.77
- f_number: 1.69
- half_field_deg: 36.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens
assembly, imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.77 mm at f/1.69, with a half field of 36.9 degrees.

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
- Half field: 36.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.467 | air | stop |
| 2 | 1.625 | 0.611 | 1.545 / 56.1 | element 1, asphere |
| 3 | 5.484 | 0.26 | air | asphere |
| 4 | 5.505 | 0.23 | 1.66 / 20.4 | element 2, asphere |
| 5 | 2.541 | 0.185 | air | asphere |
| 6 | 4.533 | 0.475 | 1.544 / 56 | element 3, asphere |
| 7 | -11.301 | 0.097 | air | asphere |
| 8 | -10.997 | 0.444 | 1.66 / 20.4 | element 4, asphere |
| 9 | 8.327 | 0.213 | air | asphere |
| 10 | 5.016 | 0.607 | 1.614 / 26 | element 5, asphere |
| 11 | -1.692 | 0.231 | air | asphere |
| 12 | -12.801 | 0.32 | 1.584 / 28.2 | element 6, asphere |
| 13 | 1.204 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.561 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.41079 | 1.1506E-02 | 1.314E-02 | -7.3636E-04 | 1.3288E-03 | 3.8008E-03 | -1.6514E-04 | 0 |
| 3 | -33.563 | -2.126E-02 | 4.5367E-03 | 1.1012E-01 | -2.2093E-01 | 1.9586E-01 | -6.8723E-02 | 0 |
| 4 | -86.34 | -2.3663E-01 | 1.9258E-01 | 3.1058E-02 | -2.0651E-01 | 1.694E-01 | -5.8324E-02 | 0 |
| 5 | -12.098 | -2.4075E-01 | 2.2517E-01 | -1.0012E-01 | 1.0429E-01 | -1.3503E-01 | 5.9224E-02 | 0 |
| 6 | -9.0967 | -6.9754E-02 | -9.7669E-02 | 1.7092E-02 | 1.8046E-01 | -2.2469E-01 | 8.0566E-02 | 0 |
| 7 | 72.757 | -9.65E-02 | -3.3088E-02 | -5.5412E-02 | 2.8369E-01 | -2.865E-01 | 8.5033E-02 | 0 |
| 8 | 51.291 | -2.786E-01 | 3.6712E-01 | -7.6254E-01 | 1.5183E+00 | -1.6745E+00 | 9.175E-01 | -2.0276E-01 |
| 9 | -90 | -2.6633E-01 | 1.3029E-01 | -8.4354E-02 | 1.991E-01 | -2.2615E-01 | 1.123E-01 | -2.0184E-02 |
| 10 | -8.2036 | -2.4576E-02 | -1.0366E-01 | -1.6681E-01 | 3.9992E-01 | -3.2285E-01 | 1.196E-01 | -1.6817E-02 |
| 11 | -7.5595 | 1.7414E-01 | -3.0026E-01 | 1.3146E-01 | 1.6032E-02 | -2.5694E-02 | 6.5651E-03 | -5.5051E-04 |
| 12 | -45.348 | -2.0867E-01 | -6.0233E-02 | 1.2711E-01 | -4.9434E-02 | 7.7273E-03 | -3.729E-04 | -1.1226E-05 |
| 13 | -7.2055 | -1.9277E-01 | 1.2088E-01 | -5.0496E-02 | 1.3798E-02 | -2.4028E-03 | 2.3573E-04 | -9.6355E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.77 | mm | 0.0151 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.01 | mm | 0.0321 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.38 | mm | 0.059 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.01 | mm | 0.0481 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.12 | mm | 0.057 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.14 | mm | 0.0171 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.87 | mm | 0.015 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
