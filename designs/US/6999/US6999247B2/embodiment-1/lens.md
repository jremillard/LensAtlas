# US6999247B2: wide projection lens with a long space for a prism, 10.9 mm, embodiment 1

- lens: US6999247B2/embodiment-1
- source: US6999247B2
- example: Embodiment 1, Table 1, in text.md
- type: projection lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: AI

## Description

A wide lens for a rear projection television with a reflecting panel. Four lenses in front spread
the light, a long space for a folding mirror follows, and a cemented group of three glasses near the
stop corrects the color. One plastic lens with aspheric surfaces is in front.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1199 from surface 1.
- Stop: surface 11.
- Aperture: not given in the text. No expected value depends on it. Use F/3 for drawings.
- Half field: 40 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 159.84227 | 6.411697 | 1.492000 / 57.1000 | asphere |
| 2 | 46.15723 | 5.850637 | air | asphere |
| 3 | 66.5005 | 3 | 1.516798 / 64.1983 |  |
| 4 | 28.28363 | 18.648015 | air |  |
| 5 | -49.98493 | 3 | 1.658436 / 50.8546 |  |
| 6 | 44.53424 | 20.088719 | air |  |
| 7 | 626.80628 | 9.51 | 1.698945 / 30.0506 |  |
| 8 | -62.13745 | 79.178183 | air |  |
| 9 | 40.67924 | 5.761268 | 1.670028 / 47.1965 |  |
| 10 | 851.23843 | 18.507094 | air |  |
| 11 | infinity | 6.133679 | air | stop |
| 12 | 61.4044 | 4.646882 | 1.487489 / 70.4412 |  |
| 13 | -24.04973 | 1.4 | 1.755199 / 27.5302 |  |
| 14 | 23.53249 | 4.183435 | 1.516798 / 64.1983 |  |
| 15 | 120.48193 | 3.740417 | air |  |
| 16 | 120.01395 | 5.1 | 1.487489 / 70.4412 |  |
| 17 | -61.01918 | 10.009065 | air |  |
| 18 | 44.56973 | 5.541293 | 1.805181 / 25.4564 |  |
| 19 | -158.56254 | 0.1 | air |  |
| 20 | infinity | 25 | 1.516798 / 64.1983 | prism |
| 21 | infinity | 5.3 | air |  |
| 22 | infinity | 2.7432 | 1.516798 / 64.1983 | cover glass |
| 23 | infinity | 0.699924 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.758245 | 4.54812E-06 | -1.52314E-09 | 4.77074E-13 | -3.2069E-17 |
| 2 | 0 | 1.15816E-06 | 1.05075E-09 | -4.86415E-12 | 1.42269E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ratio_bf_f | back distance divided by focal length | surface 19 to the image | 3.11 |  | 0.0124 | printed | Table 7, expression 1 |
| ratio_f1_f | focal length of the first group divided by focal length | surfaces 1 to 8 | -4.184 |  | 0.0335 | printed | Table 7, expression 5 |
| ratio_f2_f1 | focal length of the second group divided by that of the first | surfaces 9 to 19, 1 to 8 | -1.186 |  | 0.0095 | printed | Table 7, expression 9 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no material for the prism and the cover glass (surfaces 20 to 23). With the
  glass of index 1.516798, which other lenses of the table have, the image lies at the printed
  distance and the printed ratio of back distance and focal length follows.
- The patent does not print the focal length. The one of this table is 10.886 mm. Printed are its
  ratios to the back distance (from the last lens to the image, prism included) and to the focal
  length of the first four lenses.
- The distance of the screen is not printed. 1199 mm is the distance for which the paraxial image
  lies at the thickness of the last surface, 0.725241 mm. The patent puts the image 0.025 mm nearer,
  which is the best focus.
- The F-number is not printed. The light on the axis meets well up to about F/2.4.
- The text says an angle of view above 80 degrees, so 40 degrees is taken as the half field.
- The table was read by an AI from the text of the patent and traced before it was taken.
