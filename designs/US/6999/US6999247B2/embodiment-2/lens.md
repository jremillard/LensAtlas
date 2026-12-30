# US6999247B2: wide projection lens with a long space for a prism, 9.6 mm, embodiment 2

- lens: US6999247B2/embodiment-2
- source: US6999247B2
- example: Embodiment 2, Table 3, in text.md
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

- Object at a distance of 1130 from surface 1.
- Stop: surface 11.
- Aperture: not given in the text. No expected value depends on it. Use F/3 for drawings.
- Half field: 40 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 162.37222 | 5.5 | 1.492000 / 57.1000 | asphere |
| 2 | 43.74539 | 4.463945 | air | asphere |
| 3 | 57.22918 | 3 | 1.589000 / 61.3000 |  |
| 4 | 26.92336 | 19.648463 | air |  |
| 5 | -54.06331 | 3 | 1.658000 / 50.5000 |  |
| 6 | 40.79007 | 25.327153 | air |  |
| 7 | 771.3387 | 9.51 | 1.658000 / 50.5000 |  |
| 8 | -59.13882 | 68 | air |  |
| 9 | 37.6774 | 4.73595 | 1.684712 / 30.7818 |  |
| 10 | 128.84415 | 14.599395 | air |  |
| 11 | infinity | 14.633418 | air | stop |
| 12 | 56.1129 | 4.569562 | 1.497000 / 81.6000 |  |
| 13 | -21.62917 | 1.4 | 1.801169 / 26.0079 |  |
| 14 | 26.3335 | 3.376373 | 1.523091 / 66.4687 |  |
| 15 | 120.48193 | 1.3 | air |  |
| 16 | 67.77429 | 5.1 | 1.487000 / 70.4000 |  |
| 17 | -50.13039 | 4.024609 | air |  |
| 18 | 52.63158 | 4.569076 | 1.805000 / 25.5000 |  |
| 19 | -95.64806 | 3 | air |  |
| 20 | infinity | 25 | 1.516798 / 64.1983 | prism |
| 21 | infinity | 5.3 | air |  |
| 22 | infinity | 2.7432 | 1.516798 / 64.1983 | cover glass |
| 23 | infinity | 0.699921 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 11.535662 | 4.88572E-06 | -2.02333E-09 | 7.75047E-13 | -9.51297E-17 |
| 2 | 0 | 7.53179E-07 | 1.57433E-09 | -4.8392E-12 | 1.17385E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ratio_bf_f | back distance divided by focal length | surface 19 to the image | 3.824 |  | 0.0153 | printed | Table 7, expression 1 |
| ratio_f1_f | focal length of the first group divided by focal length | surfaces 1 to 8 | -4.96 |  | 0.0397 | printed | Table 7, expression 5 |
| ratio_f2_f1 | focal length of the second group divided by that of the first | surfaces 9 to 19, 1 to 8 | -1.005 |  | 0.008 | printed | Table 7, expression 9 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no material for the prism and the cover glass (surfaces 20 to 23). With the
  glass of index 1.516798, which other lenses of the table have, the image lies at the printed
  distance and the printed ratio of back distance and focal length follows.
- The patent does not print the focal length. The one of this table is 9.611 mm. Printed are its
  ratios to the back distance (from the last lens to the image, prism included) and to the focal
  length of the first four lenses.
- The distance of the screen is not printed. 1130 mm is the distance for which the paraxial image
  lies at the thickness of the last surface, 0.732921 mm. The patent puts the image 0.033 mm nearer,
  which is the best focus.
- The F-number is not printed. The light on the axis meets well up to about F/2.4.
- The text says an angle of view above 80 degrees, so 40 degrees is taken as the half field.
- The table was read by an AI from the text of the patent and traced before it was taken.
