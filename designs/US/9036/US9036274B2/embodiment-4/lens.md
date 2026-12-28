# Miniature camera lens, 5 elements, 1.98 mm, f/1.7

- lens: US9036274B2/embodiment-4
- source: US9036274B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.98
- f_number: 1.7
- half_field_deg: 36.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 1.98 mm at f/1.7, with a
half field of 36.7 degrees.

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
- Half field: 36.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.749 | 0.362 | 1.544 / 55.9 | element 1, asphere |
| 2 | 3.276 | 0.022 | air | asphere |
| 3 | infinity | 0.087 | air | stop |
| 4 | 1.061 | 0.22 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.031 | 0.156 | air | asphere |
| 6 | 33.302 | 0.659 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.614 | 0.057 | air | asphere |
| 8 | -0.428 | 0.324 | 1.64 / 23.3 | element 4, asphere |
| 9 | -0.763 | 0.063 | air | asphere |
| 10 | 0.774 | 0.4 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.611 | 0.5 | air | asphere |
| 12 | infinity | 0.15 | 1.517 / 64.2 |  |
| 13 | infinity | 0.244 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1.1642 | -3.7894E-02 | 2.5211E-01 | -1.4427E+00 | 4.3955E+00 | -6.0522E+00 | 8.1112E-02 | 0 |
| 2 | -18.746 | -7.927E-01 | 2.343E+00 | -3.9239E+00 | -1.9397E+00 | 6.5976E+00 | -1.452E-01 | 0 |
| 4 | -9.1517 | -6.4666E-01 | -6.4031E-01 | 2.0725E+00 | -7.7988E+00 | 1.085E+00 | 1.5401E-01 | 0 |
| 5 | -2.5144 | -7.7576E-01 | -2.1794E-01 | 9.5646E-01 | -8.8081E-01 | -2.3421E+00 | 9.7944E-01 | 0 |
| 6 | -1 | -1.9471E-01 | -1.6036E-01 | -1.2069E+00 | 2.8182E+00 | 2.7789E+00 | -7.9853E+00 | -1.9312E+00 |
| 7 | -0.75294 | 2.5035E-01 | 7.0897E-02 | -4.8442E-01 | -6.4993E-02 | 2.1259E+00 | -1.5303E+00 | 0 |
| 8 | -2.4188 | -1.4215E-01 | -6.7551E-02 | 1.0959E+00 | -1.8087E+00 | 1.1813E+00 | 1.8265E+00 | -1.9756E+00 |
| 9 | -0.81257 | 5.8856E-01 | -5.9614E-01 | 3.6856E-01 | 2.7204E-01 | -1.5575E-01 | -1.0132E-01 | 1.5568E-01 |
| 10 | -5.2411 | -2.547E-01 | 7.8537E-03 | 2.3201E-02 | 4.1871E-02 | -1.8492E-02 | -3.142E-03 | 1.9433E-03 |
| 11 | -3.4847 | -2.2366E-01 | 1.036E-01 | -5.1852E-02 | 1.4131E-02 | -2.5508E-03 | 6.6838E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.98 | mm | 0.00792 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.37 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 30.8 | mm | 0.246 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.12 | mm | 0.00896 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.45 | mm | 0.0196 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -37.32 | mm | 0.299 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
