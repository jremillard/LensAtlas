# Wide-angle lens, 5 elements, 3.57 mm, f/2.4

- lens: US10215955B2/embodiment-7
- source: US10215955B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.57
- f_number: 2.4
- half_field_deg: 47.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens system,
imaging apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 3.57 mm at f/2.4, with a half field of 47.5 degrees.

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
- Half field: 47.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.482 | 0.466 | 1.544 / 56 | element 1, asphere |
| 2 | 6.069 | 0.12 | air | asphere |
| 3 | infinity | 0.211 | air | stop |
| 4 | -6.011 | 0.517 | 1.514 / 56.8 | element 2, asphere |
| 5 | -1.822 | 0.04 | air | asphere |
| 6 | -100 | 0.457 | 1.66 / 20.4 | element 3, asphere |
| 7 | 6.233 | 0.563 | air | asphere |
| 8 | -1.884 | 1.228 | 1.544 / 56 | element 4, asphere |
| 9 | -1.025 | 0.045 | air | asphere |
| 10 | 3.582 | 0.931 | 1.639 / 23.5 | element 5, asphere |
| 11 | 1.147 | 0.8 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.308 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.9704 | 6.1591E-03 | -1.312E-02 | -3.6253E-03 | -2.6792E-02 | 1.1137E-02 | 0 | 0 |
| 2 | -70.124 | 4.8147E-03 | -5.7585E-02 | -3.2759E-02 | 2.4504E-02 | 6.5841E-03 | 0 | 0 |
| 4 | -18.737 | -5.0512E-02 | 3.2492E-02 | -3.9496E-01 | 9.5664E-01 | -1.3244E+00 | 7.4507E-01 | 0 |
| 5 | -0.45431 | -5.1638E-02 | -3.1415E-02 | 1.4226E-01 | -2.9508E-01 | 1.5176E-01 | 0 | 0 |
| 6 | -90 | -1.5234E-01 | 5.1472E-02 | -7.9267E-02 | 4.8961E-02 | -5.8112E-02 | 1.7585E-02 | 0 |
| 7 | -27.254 | -8.1687E-02 | 1.0983E-02 | 8.6757E-04 | -4.9529E-03 | 1.6482E-03 | 0 | 0 |
| 8 | -0.14992 | 9.3388E-03 | 2.6294E-02 | -8.2433E-02 | 8.1864E-02 | -3.3892E-02 | 6.8015E-03 | -5.6587E-04 |
| 9 | -1.4367 | 4.8028E-02 | -8.5821E-02 | 5.9596E-02 | -2.8535E-02 | 7.4965E-03 | -7.2721E-04 | 0 |
| 10 | -0.42051 | -5.58E-02 | 6.9414E-03 | -1.7818E-03 | 6.7741E-04 | -1.4667E-04 | 1.1137E-05 | 0 |
| 11 | -4.8612 | -2.3923E-02 | 3.5015E-03 | -4.2243E-04 | 4.6542E-05 | -5.2106E-06 | 3.3392E-07 | -7.6775E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.57 | mm | 0.0143 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.38 | mm | 0.059 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.89 | mm | 0.0391 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -8.88 | mm | 0.071 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.75 | mm | 0.022 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.11 | mm | 0.0249 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
