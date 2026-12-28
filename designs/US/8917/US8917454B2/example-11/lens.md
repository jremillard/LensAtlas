# Zoom lens, 5 elements, 7 to 28 mm, f/4.22 to 7.79

- lens: US8917454B2/example-11
- source: US8917454B2
- example: Example 11, TABLE-US-00031 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 7 to 28
- f_number: 4.22 to 7.79
- half_field_deg: 32.66 to 8.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 5
elements and 8 aspheric surfaces. The focal length is 7 to 28 mm at f/4.22 to 7.79, with a half
field of 32.66 to 8.25 degrees. The table gives 2 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d11 |
|---|---|---|---|---|---|
| 1 | 7 | 4.22 | 32.66 | 26.76 | 2.86 |
| 2 | 28 | 7.79 | 8.25 | 1.17 | 21.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 291.3887 | 1.5 | 1.53389 / 56 | element 1, asphere |
| 2 | 5.6 | 2.34 | air | asphere |
| 3 | 10.9544 | 1.88 | 1.60595 / 27 | element 2 |
| 4 | 21.6343 | d4 | air | asphere |
| 5 | infinity | 0.4 | air | stop |
| 6 | 6.2626 | 2.9 | 1.53389 / 56 | element 3, asphere |
| 7 | -11.4022 | 0.15 | air |  |
| 8 | -17.9967 | 1.48 | 1.60595 / 27 | element 4, asphere |
| 9 | 13.2556 | 3.63 | air | asphere |
| 10 | -11.0159 | 1.4 | 1.53389 / 56 | element 5, asphere |
| 11 | -8.4313 | d11 | air | asphere |
| 12 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 13 | infinity | 9.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | 9.000009 | 2.7797989E-03 | -7.0927256E-04 | 1.5554406E-04 | 2.7664452E-05 | -1.5716891E-05 | -1.5930601E-06 | 7.3200338E-07 |
| 2 | -0.1762249 | 4.6199875E-04 | 2.0662827E-03 | -1.1090094E-03 | 4.0254109E-04 | -7.1966746E-05 | -2.3516701E-06 | 8.5409849E-07 |
| 4 | -1.2442424 | 4.9021538E-04 | -1.3875019E-03 | 6.0136043E-04 | -1.3060073E-04 | -1.5805307E-06 | 3.9790636E-06 | -2.1432287E-08 |
| 6 | -5.8759924 | -3.0445469E-04 | 3.9176131E-03 | -1.213284E-03 | 2.78631E-04 | 3.2988551E-05 | -8.8628231E-06 | -1.1309385E-05 |
| 8 | -0.1657688 | -4.4806395E-04 | 1.3016736E-05 | 1.009779E-03 | -4.2265893E-04 | -1.3097307E-04 | 1.2659375E-05 | 3.8618766E-05 |
| 9 | -1.7976375 | -6.6226672E-04 | 2.0516362E-03 | 5.0188737E-04 | -4.9277472E-04 | -4.9804775E-05 | 2.7058725E-05 | 1.8822019E-05 |
| 10 | -2.4390174 | 1.1041831E-03 | -8.4111592E-04 | 9.365562E-05 | -1.8539442E-05 | -2.3775369E-05 | -1.0942142E-05 | -2.0196156E-06 |
| 11 | -3.003133 | 1.9031572E-03 | -1.5724317E-03 | 2.0688653E-04 | -8.4212052E-06 | -2.038031E-05 | -4.903987E-06 | 1.6041111E-06 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 1 | 2.4344416E-08 | -1.7387413E-08 | 1.070776E-09 |
| 2 | 7.0911798E-08 | 1.9258827E-08 | -4.669391E-09 |
| 4 | -4.3636041E-08 | -1.2628192E-08 | 1.8612073E-09 |
| 6 | 2.7039231E-06 | 0 | 0 |
| 8 | -7.8285013E-06 | 0 | 0 |
| 9 | -2.3384312E-06 | 0 | 0 |
| 10 | 4.8954146E-06 | 0 | 0 |
| 11 | 1.4746402E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7 | mm | 0.051 | printed | TABLE-US-00031 or the text next to it |
| f_2 | focal length | position 2 | 28 | mm | 0.112 | printed | TABLE-US-00031 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field.
