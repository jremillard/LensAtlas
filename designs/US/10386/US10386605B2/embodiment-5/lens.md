# Camera lens, 5 elements, 10 mm, f/2.8

- lens: US10386605B2/embodiment-5
- source: US10386605B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 2.8
- half_field_deg: 14
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing assembly, image
capturing apparatus, and electronic device comprising five-lens system having inflection point". It
has 5 elements and 10 aspheric surfaces. The focal length is 10 mm at f/2.8, with a half field of 14
degrees.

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
- Half field: 14.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.79 | air | stop |
| 2 | 2.449 | 1.948 | 1.544 / 55.9 | element 1, asphere |
| 3 | 157.474 | 0.377 | air | asphere |
| 4 | -2.277 | 0.451 | 1.66 / 20.4 | element 2, asphere |
| 5 | -7.114 | 0.162 | air | asphere |
| 6 | 8.809 | 0.614 | 1.66 / 20.4 | element 3, asphere |
| 7 | 26.931 | 0.268 | air | asphere |
| 8 | -3.197 | 0.724 | 1.66 / 20.4 | element 4, asphere |
| 9 | -3.151 | 0.392 | air | asphere |
| 10 | -25.723 | 0.445 | 1.544 / 55.9 | element 5, asphere |
| 11 | 15.559 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 3.756 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.34825 | -3.154E-03 | 2.8498E-04 | -5.3145E-04 | 1.4765E-04 | -2.3018E-05 | 0 |
| 3 | -99 | 3.2221E-02 | -8.6956E-03 | -6.3796E-03 | 5.5828E-03 | -9.2421E-04 | 0 |
| 4 | -16.707 | 1.1728E-01 | -1.2785E-01 | 6.2301E-02 | -1.2241E-02 | 3.0213E-04 | 0 |
| 5 | -56.125 | 3.3728E-01 | -4.3295E-01 | 3.4406E-01 | -1.8195E-01 | 6.4051E-02 | -1.0436E-02 |
| 6 | 31.153 | 7.8446E-02 | -2.2635E-01 | 2.3119E-01 | -1.4772E-01 | 5.8334E-02 | -9.5736E-03 |
| 7 | 18.397 | -3.1844E-02 | -3.3216E-02 | 7.9509E-02 | -5.3637E-02 | 1.2629E-02 | 0 |
| 8 | -6.2153 | 4.8784E-02 | -6.5104E-02 | 1.2279E-01 | -1.0368E-01 | 3.8244E-02 | -5.2081E-03 |
| 9 | -4.1401 | 2.4205E-02 | -2.5368E-02 | 4.9285E-02 | -4.1534E-02 | 1.5078E-02 | -1.9137E-03 |
| 10 | 89.439 | -1.1385E-01 | 7.6606E-03 | 3.2033E-02 | -3.2357E-02 | 1.1318E-02 | -1.1833E-03 |
| 11 | 75.519 | -1.0901E-01 | 3.2419E-02 | -6.1525E-03 | -2.7516E-03 | 1.5909E-03 | -2.2988E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.56 | mm | 0.0365 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.27 | mm | 0.0422 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 19.57 | mm | 0.157 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 45.74 | mm | 0.366 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -17.76 | mm | 0.142 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
