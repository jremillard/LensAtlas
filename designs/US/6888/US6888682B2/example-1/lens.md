# Wide zoom projector lens 20.49 to 34.84 mm, F/2.07 to F/2.7, example 1

- lens: US6888682B2/example-1
- source: US6888682B2
- example: Embodiment 1, Table 1, in text.md
- type: zoom projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 20.49 to 34.84
- f_number: 2.07
- half_field_deg: 32.825
- wavelength_um: 0.5876
- reading: AI

## Description

A wide zoom lens for a projector with a tiny mirror display (DMD), by Pentax. A negative group in
front and a positive group behind move for zooming.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2000 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.825 degrees.
- Image plane at the printed distance, the last thickness.

| position | d10 | d20 | focal length | F-number | half field (deg) |
|---|---|---|---|---|---|
| 1 | 21.9 | 38.7 | 20.49 | 2.07 | 32.825 |
| 2 | 11.13 | 46.1 | 26.41 | 2.33 | 26.35 |
| 3 | 2.1 | 56.67 | 34.84 | 2.7 | 20.48 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.806 | 1.7 | 1.80420/46.50 |  |
| 2 | 19.421 | 4.6 | air |  |
| 3 | 339.559 | 3.22 | 1.50914/56.41 | asphere |
| 4 | 146.858 | 11.82 | air | asphere |
| 5 | -37.83 | 1.59 | 1.49700/81.61 |  |
| 6 | 176.091 | 0.53 | air |  |
| 7 | 55.888 | 6 | 1.80518/25.46 |  |
| 8 | -638.362 | 6.1 | air |  |
| 9 | -22.304 | 1.2 | 1.69680/55.46 |  |
| 10 | -30.294 | d10 | air |  |
| 11 | 26.674 | 6.7 | 1.66910/55.40 | asphere |
| 12 | -58.835 | 0.88 | air | asphere |
| 13 | 52.722 | 2.4 | 1.69680/55.46 |  |
| 14 | 64.463 | 1.15 | 1.75520/27.53 |  |
| 15 | 27.18 | 8.11 | air |  |
| 16 | -34.072 | 1.07 | 1.80610/33.27 |  |
| 17 | 76.559 | 5.92 | 1.48749/70.45 |  |
| 18 | -25.425 | 0.1 | air |  |
| 19 | 138.095 | 4.56 | 1.51760/63.50 |  |
| 20 | -36.649 | d20 | air | asphere |
| 21 | infinity | 3 | 1.51680/64.20 | cover glass of the display |
| 22 | infinity | 0.42 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 376.158 | 6.73786E-05 | -1.52616E-07 | 5.16285E-10 | -5.35296E-13 |
| 4 | 51.0936 | 5.8401E-05 | -1.96316E-07 | 6.75631E-10 | -1.27628E-12 |
| 11 | 0.225323 | -6.36685E-06 | -3.36434E-09 | 1.37668E-11 | -3.38975E-14 |
| 12 | -3.64182 | 9.74482E-06 | -2.81257E-09 | 0 | 0 |
| 20 | -17.1317 | -3.63413E-05 | 1.84683E-07 | -5.78782E-10 | 9.36511E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_1 | distance from the last surface to the paraxial image | position 1 | 0.42 | mm | 0.07 | printed | bf in the table header |
| image_2 | distance from the last surface to the paraxial image | position 2 | 0.42 | mm | 0.07 | printed | bf in the table header |
| image_3 | distance from the last surface to the paraxial image | position 3 | 0.42 | mm | 0.07 | printed | bf in the table header |

## Printed but not compared

- Focal lengths: they belong to another focus setting, see the notes.
- Curves of the aberration plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The spacings are those for a screen 2 m in front of the lens: Table 3 (example 2) shows that the
  table holds the spacing for 2 m, and in all five examples the image stays at one place over the
  whole zoom range only with the screen at 2 m.
- The printed focal lengths (20.49, 26.41, 34.84) belong to a lens focused on a far screen. With the
  spacings for 2 m the calculated ones are 0.5 to 1.7 % shorter.
- Printed back focal distance: 42.12, counted from surface 20 at the wide end and including the 3 mm
  of glass. This leaves 0.42 mm behind the cover glass.
- The patent numbers the surfaces 11 to 42; here they are counted from 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
