# Miniature camera lens, 4 elements, 1.329 mm, f/2

- lens: US9958643B2/embodiment-6
- source: US9958643B2
- example: Embodiment 6, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.329
- f_number: 2
- half_field_deg: 37.51
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical
image capturing system". It has 4 elements and 8 aspheric surfaces. The focal length is 1.329 mm at
f/2, with a half field of 37.51 degrees.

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
- Half field: 37.512 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.852727177 | 0.175 | 1.584 / 29.88 | element 1, asphere |
| 2 | 0.831996164 | 0.091 | air | asphere |
| 3 | infinity | 0.054 | air | stop |
| 4 | 0.761891411 | 0.289 | 1.545 / 55.96 | element 2, asphere |
| 5 | -3.904738276 | 0.165 | air | asphere |
| 6 | -0.361643479 | 0.175 | 1.642 / 22.46 | element 3, asphere |
| 7 | -0.367957202 | 0.05 | air | asphere |
| 8 | 0.829526508 | 0.175 | 1.642 / 22.46 | element 4, asphere |
| 9 | 0.537691373 | 0.133 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.13 |  |
| 11 | infinity | 0.403 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -15.57647 | 3.496099E+00 | -1.127991E+02 | 3.028273E+03 | -5.234801E+04 | 5.430169E+05 | -3.29419E+06 | 1.075724E+07 |
| 2 | -32.77776 | 4.07062E+00 | -3.227539E+01 | -2.350251E+03 | 8.78511E+04 | -1.475501E+06 | 1.338238E+07 | -6.336433E+07 |
| 4 | -0.2789439 | -1.04547E+00 | -2.564283E+01 | 1.176839E+03 | -3.996886E+04 | 7.157242E+05 | -7.321641E+06 | 3.923895E+07 |
| 5 | -28.3668 | -1.071473E+00 | -5.128397E+01 | 1.010546E+03 | -2.036338E+04 | 2.273671E+05 | -1.326611E+06 | 3.816418E+06 |
| 6 | -0.8227774 | -7.042761E-02 | 4.173408E+01 | -2.176985E+03 | 3.762443E+04 | -2.413331E+05 | 3.738232E+05 | 2.097561E+06 |
| 7 | -1.160439 | -1.595838E+00 | 5.861257E+01 | -6.395381E+02 | -1.481922E+03 | 1.134396E+05 | -9.795245E+05 | 3.40794E+06 |
| 8 | -51.34444 | -4.577708E-01 | -1.934862E+01 | 1.955137E+02 | -1.52958E+03 | 1.081871E+04 | -5.450324E+04 | 1.527241E+05 |
| 9 | -10.33455 | -2.412686E+00 | 1.478557E+01 | -1.211551E+02 | 7.099192E+02 | -2.582762E+03 | 5.449786E+03 | -6.031428E+03 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -1.459442E+07 | 1.874288E+01 |
| 2 | 1.229646E+08 | 0 |
| 4 | -8.582584E+07 | 0 |
| 5 | -4.104192E+06 | 0 |
| 6 | -6.82218E+06 | 0 |
| 7 | -4.349295E+06 | 0 |
| 8 | -1.771508E+05 | 0 |
| 9 | 2.609779E+03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.329 | mm | 0.006 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 27.43 | mm | 0.219 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.19 | mm | 0.00952 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.29 | mm | 0.0263 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.09 | mm | 0.0247 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element1` (calculated 27.7429): very weak meniscus element, so the small
  index difference (patent at 555 nm, printed d-line index) changes its focal length strongly.
- **Doubtful value** `f_element3` (calculated 3.33725): patent's element focal length is at the 555
  nm reference; the printed index 1.642 is the d-line value.
