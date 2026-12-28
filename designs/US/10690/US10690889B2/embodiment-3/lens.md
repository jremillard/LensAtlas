# Miniature camera lens, 5 elements, 6.209 mm, f/1.8

- lens: US10690889B2/embodiment-3
- source: US10690889B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.209
- f_number: 1.8
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical
image capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 6.209 mm at
f/1.8, with a half field of 20 degrees.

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
- Half field: 19.9963 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2 | air | stop |
| 2 | -11.75232151 | 1.487 | 1.5441 / 56.0637 | element 1, asphere |
| 3 | -2.222219893 | 0.159 | air | asphere |
| 4 | -2.177554354 | 0.999 | 1.66099 / 20.3809 | element 2, asphere |
| 5 | -2.442066392 | 0.1 | air | asphere |
| 6 | 3.667844409 | 0.839 | 1.5441 / 56.0637 | element 3, asphere |
| 7 | 4.607507323 | 0.256 | air | asphere |
| 8 | -26.21785173 | 0.73 | 1.66099 / 20.3809 | element 4, asphere |
| 9 | 2.236975005 | 0.669 | air | asphere |
| 10 | 2.403368712 | 1.5 | 1.5441 / 56.0637 | element 5, asphere |
| 11 | 20.94196511 | 0.228 | air | asphere |
| 12 | infinity | 0.15 | 1.517 / 64.13 |  |
| 13 | infinity | 2.887 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -79.39146 | -1.465223E-02 | 2.263234E-03 | -7.233651E-04 | 9.76714E-05 |
| 3 | 0 | 1.768331E-02 | 9.173021E-03 | -3.365912E-03 | 5.085598E-04 |
| 4 | 0 | 1.531512E-02 | 1.455119E-02 | -4.592298E-03 | 6.531089E-04 |
| 5 | 0 | 1.175377E-02 | 7.498516E-03 | -1.828378E-03 | 2.083852E-04 |
| 6 | 0 | -8.179961E-03 | 2.865687E-03 | -3.658498E-04 | -3.481358E-05 |
| 7 | 0 | 3.518529E-02 | -2.923388E-02 | 5.97419E-03 | -4.490713E-04 |
| 8 | 0 | 6.214536E-02 | -2.879569E-02 | 5.962952E-03 | -4.243846E-04 |
| 9 | 0 | -4.512325E-02 | 7.944868E-03 | -5.817546E-04 | 5.10588E-05 |
| 10 | -1.301536 | -2.374358E-02 | 4.48874E-03 | -9.384138E-04 | 6.184391E-05 |
| 11 | 87.32091 | 7.838751E-03 | -2.160798E-03 | 1.255253E-04 | -3.268125E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.2088 | mm | 0.0248 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.75801 | mm | 0.0381 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 58.9479 | mm | 0.472 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 25.049 | mm | 0.2 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.05963 | mm | 0.0245 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.83544 | mm | 0.0387 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful values** `f_element2` (calculated 60.4716), `f_element4` (calculated -3.08671): focal
  lengths are computed at the patent's 555 nm reference wavelength, the table indices are d-line; at
  the 555 nm index the element gives the printed value.
