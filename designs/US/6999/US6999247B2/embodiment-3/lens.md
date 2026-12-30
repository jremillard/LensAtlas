# US6999247B2: wide projection lens with a long space for a prism, 10.9 mm, embodiment 3

- lens: US6999247B2/embodiment-3
- source: US6999247B2
- example: Embodiment 3, Table 5, in text.md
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

- Object at a distance of 1192 from surface 1.
- Stop: surface 11.
- Aperture: not given in the text. No expected value depends on it. Use F/3 for drawings.
- Half field: 40 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 179.31157 | 5.5 | 1.492000 / 57.1000 | asphere |
| 2 | 47.98421 | 6.24324 | air | asphere |
| 3 | 65.06308 | 3 | 1.516798 / 64.1983 |  |
| 4 | 28.86925 | 18.377506 | air |  |
| 5 | -52.75706 | 3 | 1.658436 / 50.8546 |  |
| 6 | 43.24918 | 21.723358 | air |  |
| 7 | 389.88262 | 9.51 | 1.698945 / 30.0506 |  |
| 8 | -68.3973 | 78 | air |  |
| 9 | 44.5692 | 5.331807 | 1.670028 / 47.1965 |  |
| 10 | 388.76642 | 19.852939 | air |  |
| 11 | infinity | 9.388635 | air | stop |
| 12 | 59.40819 | 4.758666 | 1.487489 / 70.4412 |  |
| 13 | -24.08164 | 0.2 | air |  |
| 14 | -23.92828 | 1.4 | 1.755199 / 27.5302 |  |
| 15 | 25.0626 | 5.1 | 1.516798 / 64.1983 |  |
| 16 | 120.48193 | 1 | air |  |
| 17 | 109.82801 | 5.1 | 1.487489 / 70.4412 |  |
| 18 | -59.87139 | 9.507658 | air |  |
| 19 | 52.08301 | 5.474905 | 1.805181 / 25.4564 |  |
| 20 | -97.60022 | 3 | air |  |
| 21 | infinity | 25 | 1.516798 / 64.1983 | prism |
| 22 | infinity | 5.3 | air |  |
| 23 | infinity | 2.7432 | 1.516798 / 64.1983 | cover glass |
| 24 | infinity | 0.700009 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 3.440341 | 4.7223E-06 | -1.54368E-09 | 4.28624E-13 | -5.78073E-18 |
| 2 | 0 | 1.20326E-06 | 1.48442E-09 | -4.62754E-12 | 1.28341E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ratio_bf_f | back distance divided by focal length | surface 20 to the image | 3.384 |  | 0.0135 | printed | Table 7, expression 1 |
| ratio_f1_f | focal length of the first group divided by focal length | surfaces 1 to 8 | -4.281 |  | 0.0342 | printed | Table 7, expression 5 |
| ratio_f2_f1 | focal length of the second group divided by that of the first | surfaces 9 to 20, 1 to 8 | -1.162 |  | 0.0093 | printed | Table 7, expression 9 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no material for the prism and the cover glass (surfaces 21 to 24). With the
  glass of index 1.516798, which other lenses of the table have, the image lies at the printed
  distance and the printed ratio of back distance and focal length follows.
- The patent does not print the focal length. The one of this table is 10.860 mm. Printed are its
  ratios to the back distance (from the last lens to the image, prism included) and to the focal
  length of the first four lenses.
- The distance of the screen is not printed. 1192 mm is the distance for which the paraxial image
  lies at the thickness of the last surface, 0.725046 mm. The patent puts the image 0.025 mm nearer,
  which is the best focus.
- The F-number is not printed. The light on the axis meets well up to about F/2.4.
- The text says an angle of view above 80 degrees, so 40 degrees is taken as the half field.
- The table was read by an AI from the text of the patent and traced before it was taken.
