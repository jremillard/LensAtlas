# Relay lens to use small-camera sensors with film lenses, 9 elements, 0.184 times

- lens: US5703716A/table-3
- source: US5703716A
- example: Table 3 in text.md
- type: relay lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.184
- numerical_aperture: 0.246
- wavelength_um: 0.5461
- reading: AI

## Description

A relay lens by Nikon for video cameras. The picture that a lens for large film makes is copied 5.4
times smaller to the sensors. A field lens stands in the first picture. A long prism turns the
picture upright, and a second prism splits the colors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index at the e line (546.1 nm), Abbe number at the d line.

## System

- Object at a distance of -5.3681 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.04534.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 5.4 | 1.90864 / 35.72 | element 1 |
| 2 | -62.96342 | 0.1 | air |  |
| 3 | 39.29801 | 6.23 | 1.90864 / 35.72 | element 2 |
| 4 | 145.68096 | 37.949 | air |  |
| 5 | 160.09785 | 0.9 | 1.50349 / 56.41 | element 3 |
| 6 | 11.78913 | 3.6 | air |  |
| 7 | -25.46913 | 0.9 | 1.50349 / 56.41 | element 4 |
| 8 | 19.55444 | 3.3 | 1.90864 / 35.72 | element 5 |
| 9 | -89.97775 | 0.6 | air |  |
| 10 | infinity | 76.62 | 1.57125 / 56.05 | prism that turns the picture upright, drawn straight |
| 11 | infinity | 0.9 | air |  |
| 12 | infinity | 22.1 | air | stop |
| 13 | 43.6562 | 1.5 | 1.67765 / 32.17 | element 6 |
| 14 | 40.75729 | 3.5 | air |  |
| 15 | 58.45638 | 1.2 | 1.81267 / 25.35 | element 7 |
| 16 | 29.62691 | 4.2 | 1.49926 / 82.52 | element 8 |
| 17 | -47.20423 | 2.7 | air |  |
| 18 | 34.13319 | 3 | 1.75151 / 52.3 | element 9 |
| 19 | 663.15356 | 4.9 | air |  |
| 20 | infinity | 11 | 1.51872 / 64.1 | color separating prism |
| 21 | infinity | 29 | 1.60718 / 38.03 | color separating prism |
| 22 | infinity | 8.912294 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_2 | focal length of surfaces 5 to 9 |  | -39.87 | mm | 0.02 | printed | Table 3 in text.md |
| f_3 | focal length of surfaces 13 to 19 |  | 30.79 | mm | 0.03 | printed | Table 3 in text.md |
| f_r | focal length of surfaces 5 to 19 |  | 12.26 | mm | 0.02 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first picture lies 5.37 mm behind the front of the first lens, so inside it. This place is not
  printed. It is calculated from the printed magnification -0.184, and with it the printed exit
  pupil at 2881 mm from the second picture follows (table: 3013 mm).
- The printed focal lengths of the three parts also follow: f_2 = -39.87, f_3 = 30.79 and f_r =
  12.26 mm.
- The patent prints the numerical aperture on the side of the first picture as 0.04534, which makes
  0.246 at the second picture.
- The patent calls the e line 541.6 nm; the real value is 546.1 nm.
- The table was read by an AI from the text of the patent and traced before it was taken.
