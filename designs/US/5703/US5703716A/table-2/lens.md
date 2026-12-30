# Relay lens to use small-camera sensors with film lenses, 9 elements, 0.184 times

- lens: US5703716A/table-2
- source: US5703716A
- example: Table 2 in text.md
- type: relay lens
- elements: 8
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

- Object at a distance of -8.6769 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.0453.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 5.2 | 1.90864 / 35.72 | element 1 |
| 2 | -161.61368 | 0.1 | air |  |
| 3 | 39.72515 | 5.6 | 1.90864 / 35.72 | element 2 |
| 4 | 132.04733 | 38.703 | air |  |
| 5 | 184.45498 | 1 | 1.51679 / 54.55 | element 3 |
| 6 | 13.34484 | 3.5 | air |  |
| 7 | -33.71448 | 1 | 1.5204 / 60.23 | element 4 |
| 8 | 22.53874 | 3 | 1.90864 / 35.72 | element 5 |
| 9 | -111.28264 | 0.7 | air |  |
| 10 | infinity | 76.62 | 1.57125 / 56.05 | prism that turns the picture upright, drawn straight |
| 11 | infinity | 2.92 | air |  |
| 12 | infinity | 19.908 | air | stop |
| 13 | 63.21907 | 1.2 | 1.81267 / 25.35 | element 6 |
| 14 | 27.11073 | 1 | air |  |
| 15 | 28.52426 | 3.8 | 1.49926 / 82.52 | element 7 |
| 16 | -43.70318 | 2.7 | air |  |
| 17 | 37.18757 | 2.2 | 1.79192 / 47.47 | element 8 |
| 18 | -815.63911 | 2.9 | air |  |
| 19 | infinity | 11 | 1.51872 / 64.1 | color separating prism |
| 20 | infinity | 29 | 1.60718 / 38.03 | color separating prism |
| 21 | infinity | 10.597026 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_2 | focal length of surfaces 5 to 9 |  | -42.82 | mm | 0.02 | printed | Table 2 in text.md |
| f_3 | focal length of surfaces 13 to 18 |  | 29.5 | mm | 0.03 | printed | Table 2 in text.md |
| f_r | focal length of surfaces 5 to 18 |  | 12.53 | mm | 0.02 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first picture lies 8.68 mm behind the front of the first lens, so inside it. This place is not
  printed. It is calculated from the printed magnification -0.184, and with it the printed exit
  pupil at -267 mm from the second picture follows (table: -264 mm).
- The printed focal lengths of the three parts also follow: f_2 = -42.82, f_3 = 29.5 and f_r = 12.53
  mm.
- The patent prints the numerical aperture on the side of the first picture as 0.0453, which makes
  0.246 at the second picture.
- The patent calls the e line 541.6 nm; the real value is 546.1 nm.
- The index of surface 182 of the patent is printed as 1.09864. Used here: 1.90864, as for the same
  glass in the other tables.
- The radius of surface 232 is printed as "{28". It is the plane front of the prism, as in the other
  tables.
- The table was read by an AI from the text of the patent and traced before it was taken.
