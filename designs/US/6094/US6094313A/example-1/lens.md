# Zoom lens, 12 elements, 36.5497 to 200.15 mm, f/4.38 to 9.63

- lens: US6094313A/example-1
- source: US6094313A
- example: Example 1 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 36.5497 to 200.15
- f_number: 4.38 to 9.63
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 12 elements and
3 aspheric surfaces. The focal length is 36.5497 to 200.15 mm at f/4.38 to 9.63. The table gives 5
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d12 | d20 | d24 |
|---|---|---|---|---|---|---|
| 1 | 36.5497 | 4.38 | 1.28716 | 2.60928 | 20.94514 | 7.289291 |
| 2 | 38.9 | 4.51 | 3.25 | 2.60928 | 19.91214 | 8.538396 |
| 3 | 86.5 | 5.75 | 17.22 | 2.37114 | 8.40527 | 36.89058 |
| 4 | 176.2 | 8.51 | 21.6582 | 2.019 | 2.15425 | 93.47946 |
| 5 | 200.15 | 9.63 | 21.79915 | 1.79018 | 1.45 | 109.6129 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -62.78365 | 1.45 | 1.834 / 37.2 | element 1 |
| 2 | -2512.44773 | 0.1 | air |  |
| 3 | 74.00764 | 3.15 | 1.48749 / 70.2 | element 2 |
| 4 | -93.66424 | 0.1 | air |  |
| 5 | 33.77924 | 4.2 | 1.497 / 81.6 | element 3 |
| 6 | -1254.98741 | d6 | air |  |
| 7 | -40.42074 | 1.2 | 1.7725 / 49.6 | element 4 |
| 8 | 16.42014 | 1.05 | air |  |
| 9 | 30.53437 | 2.65 | 1.84666 / 23.8 | element 5 |
| 10 | -31.61984 | 0.77 | air |  |
| 11 | -19.24809 | 1.15 | 1.61772 / 49.8 | element 6 |
| 12 | -25.76696 | d12 | air |  |
| 13 | infinity | 0.75 | air | stop |
| 14 | 125.88236 | 3.45 | 1.57099 / 59.5 | element 7 |
| 15 | -16.49758 | 0.1 | air | asphere |
| 16 | -25.07421 | 1.2 | 1.80518 / 25.4 | element 8 |
| 17 | 20.92933 | 8.15 | 1.56384 / 60.7 | element 9 |
| 18 | -48.64432 | 1.534 | air | asphere |
| 19 | -57.11111 | 2.65 | 1.72916 / 54.7 | element 10 |
| 20 | -18.5163 | d20 | air |  |
| 21 | -45.46824 | 3.6 | 1.84666 / 23.8 | element 11 |
| 22 | -19.79729 | 1.128 | air |  |
| 23 | -15.44019 | 1.6 | 1.7725 / 49.6 | element 12, asphere |
| 24 | 57.74058 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 0 | 3.23999E-05 | 2.67357E-08 | -1.05591E-09 | 9.00554E-12 |
| 18 | 0 | 2.89739E-07 | 4.97211E-08 | -9.52729E-10 | 5.48039E-12 |
| 23 | 0 | 2.5779E-05 | 7.8006E-08 | -1.5033E-10 | 1.7915E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.5497 | mm | 0.146 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 38.9 | mm | 0.156 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 86.5 | mm | 0.346 | printed | Example 1 in text.md |
| f_4 | focal length | position 4 | 176.2 | mm | 0.705 | printed | Example 1 in text.md |
| f_5 | focal length | position 5 | 200.15 | mm | 0.801 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the index 1.53996 for the lens behind the stop (surfaces 14 and 15). It must be
  1.57099: this one number makes all five printed focal lengths follow to 5 digits, no other single
  number does, and the light is then sharp. With 1.53996 the focal lengths are 16 to 52 % long. A
  glass with exactly this index exists (Ohara BAL2, Abbe number 50.8). The printed Abbe number 59.5
  is kept, because the patent uses it in its own value v_P3.
- The table was read by an AI from the text of the patent and traced before it was taken.
