# Compact camera zoom, 7.5x

- lens: US9128273B2/example-1
- source: US9128273B2
- example: Numerical Example 1
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 5.15 to 38.80
- f_number: 3.24 to 7.00
- half_field_deg: 32.91 to 5.70 (without distortion)
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a compact camera whose barrel folds into the body. It has four units with
positive, negative, positive and positive power, and a flat glass block in front of the sensor.
Unit 1 (a cemented doublet) and unit 3 (with the stop) move forward from wide to tele, unit 2
moves between them, and unit 4 is used for focusing. Only the first positive element of unit 3
is aspheric. The wide end has strong barrel distortion, which the camera corrects in software.

![FIG. 1](../figures/fig-1.png)

![FIG. 2A, the aberrations at the wide end](../figures/fig-2a.png)

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = (h²/R) / (1 + sqrt(1 - (1+K)(h/R)²)) + A4 h⁴ + A6 h⁶ + A8 h⁸, where h is the
  distance from the axis.
- Back focus in air: from surface 18 to the paraxial image, with the glass block replaced by
  its thickness divided by its index.

## System

- Object at infinity.
- Stop: surface 10. It lies 0.40 behind the vertex of surface 11, and its thickness of -0.40
  is printed that way. Surface 13 is a second stop and surface 16 a flare cutter; neither has a
  printed diameter, so both are only planes here.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| wide | 5.15 | 3.24 | 32.91 | 0.35 | 12.34 | 5.75 | 2.88 |
| middle | 13.89 | 4.14 | 15.44 | 5.48 | 4.42 | 8.21 | 5.37 |
| tele | 38.8 | 7.0 | 5.7 | 8.53 | 0.7 | 23.34 | 2.42 |
| zoom4 | 7.29 | 3.57 | 26.49 | 1.59 | 8.45 | 6.24 | 4.09 |
| zoom5 | 30.65 | 6.06 | 7.21 | 8.23 | 1.73 | 19.1 | 2.51 |

The patent has no names for the positions. The first three are the ones in FIG. 2A to 2C.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.849 | 0.5 | 1.95906 / 17.5 | unit 1 |
| 2 | 11.331 | 2.4 | 1.88300 / 40.8 |  |
| 3 | 76.277 | d3 | air |  |
| 4 | 104.702 | 0.4 | 1.88300 / 40.8 | unit 2 |
| 5 | 5.139 | 2.5 | air |  |
| 6 | -13.411 | 0.4 | 1.77250 / 49.6 |  |
| 7 | 51.374 | 0.1 | air |  |
| 8 | 12.872 | 1.1 | 1.95906 / 17.5 |  |
| 9 | 115.965 | d9 | air |  |
| 10 | infinity | -0.4 | air | stop, unit 3 |
| 11 | 4.548 | 1.55 | 1.76802 / 49.2 | asphere |
| 12 | -38.972 | 0.2 | air | asphere |
| 13 | infinity | 0.0 | air | second stop |
| 14 | 5.907 | 0.4 | 1.92286 / 18.9 |  |
| 15 | 3.299 | 1.0 | air |  |
| 16 | infinity | d16 | air | flare cutter |
| 17 | 10.381 | 1.75 | 1.60311 / 60.6 | unit 4 |
| 18 | 76.104 | d18 | air |  |
| 19 | infinity | 1.0 | 1.51633 / 64.1 | glass block |
| 20 | infinity | 1.0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | -7.30686E-01 | -1.41734E-04 | -2.78678E-05 | -1.53266E-06 |
| 12 | -2.51101E+00 | 2.11418E-04 | -5.24388E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_wide | focal length | wide | 5.15 | mm | 0.0206 | printed | Various data |
| f_middle | focal length | middle | 13.89 | mm | 0.0556 | printed | Various data |
| f_tele | focal length | tele | 38.8 | mm | 0.1552 | printed | Various data |
| f_zoom4 | focal length | zoom4 | 7.29 | mm | 0.0292 | printed | Various data |
| f_zoom5 | focal length | zoom5 | 30.65 | mm | 0.1226 | printed | Various data |
| bf_wide | paraxial focus from the last surface with power, plane plates counted as thickness / index | wide | 4.54 | mm | 0.0182 | printed | BF, Various data |
| bf_middle | paraxial focus from the last surface with power, plane plates counted as thickness / index | middle | 7.03 | mm | 0.0281 | printed | BF, Various data |
| bf_tele | paraxial focus from the last surface with power, plane plates counted as thickness / index | tele | 4.08 | mm | 0.0163 | printed | BF, Various data |
| bf_zoom4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | zoom4 | 5.75 | mm | 0.023 | printed | BF, Various data |
| bf_zoom5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | zoom5 | 4.16 | mm | 0.0166 | printed | BF, Various data |
| f_unit1 | focal length of unit 1 |  | 23.09 | mm | 0.185 | printed | Zoom lens unit data |
| f_unit2 | focal length of unit 2 |  | -5.94 | mm | 0.048 | printed | Zoom lens unit data |
| f_unit3 | focal length of unit 3 |  | 9.68 | mm | 0.077 | printed | Zoom lens unit data |
| f_unit4 | focal length of unit 4 |  | 19.73 | mm | 0.158 | printed | Zoom lens unit data |
| dist_wide | distortion against f tan(angle) | wide, at image height 3.33 | -15.7 | % | 0.7 | plot | FIG. 2A, top of the curve |
| dist_middle | distortion against f tan(angle) | middle, at image height 3.84 | -2.0 | % | 0.2 | plot | FIG. 2B, top of the curve |
| dist_tele | distortion against f tan(angle) | tele, at image height 3.88 | 2.15 | % | 0.2 | plot | FIG. 2C, top of the curve |

## Printed but not compared

- Image height (3.33, 3.84, 3.88, 3.63, 3.88): used as the condition for the distortion.
- Entire lens length: it follows from the table by adding.
- The other curves in FIG. 2A to 2C: not read from the plots yet.

## Notes

- The printed half fields equal arctan(image height / focal length). They leave out the
  distortion. At the wide end, light reaches the printed height of 3.33 from about 37.5 degrees,
  not from 32.91.
- FIG. 2 labels its curves with the same angles. The upper end of each curve is therefore taken as
  the printed image height. This choice was made after a first run: with the angle instead, the
  distortion at the wide end is -12.3% and not the -15.7% of the plot.
- A second AI compared the numbers with the source and found no mistake.
- The printed BF runs from the last lens to the image, with the glass block counted as air.
