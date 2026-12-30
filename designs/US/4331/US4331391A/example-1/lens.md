# Wide-angle lens, 14 elements, 1 mm, f/4.937

- lens: US4331391A/example-1
- source: US4331391A
- example: EXAMPLE I in text.md
- type: wide-angle lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4.937
- half_field_deg: 47
- wavelength_um: 0.5876
- reading: AI

## Description

A nearly symmetric wide-angle lens of 14 elements for aerial photography, by the United States Air
Force. Two aspheric surfaces face the stop in the middle. The full field is 94 degrees, at about
f/5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.4832 | 0.1016 | 1.6433 / 47.76 | element 1 |
| 2 | 0.6274 | 0.0773 | air |  |
| 3 | 1.423 | 0.0323 | 1.755 / 53.28 | element 2 |
| 4 | 0.3337 | 0.1054 | air |  |
| 5 | 0.4398 | 0.0836 | 1.8807 / 41.06 | element 3 |
| 6 | 1.2063 | 0.0523 | air |  |
| 7 | 2.051 | 0.0378 | 1.6129 / 36.95 | element 4 |
| 8 | 0.1739 | 0.0884 | 1.5567 / 58.54 | element 5 |
| 9 | 1.0724 | 0.0189 | 1.7755 / 37.9 | element 6 |
| 10 | 3.1058 | 0.0243 | 1.7847 / 26.1 | element 7 |
| 11 | 18.287219 | 0.0204 | air | asphere |
| 12 | infinity | 0.0417 | air | stop |
| 13 | 5.439394 | 0.0243 | 1.7847 / 26.1 | element 8, asphere |
| 14 | -3.1058 | 0.0189 | 1.8807 / 41.06 | element 9 |
| 15 | -1.0724 | 0.0938 | 1.5567 / 58.54 | element 10 |
| 16 | -0.1739 | 0.0323 | 1.6129 / 36.95 | element 11 |
| 17 | -2.051 | 0.0709 | air |  |
| 18 | -1.9043 | 0.0852 | 1.8807 / 41.06 | element 12 |
| 19 | -0.4931 | 0.2229 | air |  |
| 20 | -0.3584 | 0.0323 | 1.7885 / 50.45 | element 13 |
| 21 | -1.1833 | 0.0018 | air |  |
| 22 | -1.1792 | 0.126 | 1.6433 / 47.76 | element 14 |
| 23 | -1.2623 | 0.3225 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | 3.2272E-01 | -3.8786E+01 | 6.3812E+02 | -1.0643E+04 |
| 13 | 0 | 1.39282E+00 | 3.6356E+01 | -7.2012E+02 | 1.5382E+04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | EXAMPLE I in text.md |
| bf | paraxial focus from the last surface |  | 0.3225 | mm | 0.006 | printed | EXAMPLE I in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are for a calibrated focal length of 1, the focal length that spreads the distortion
  best.
- The stop is given in a footnote as a distance behind surface R11. It has a row of its own here, so
  the surface numbers behind it are one higher. Its printed clear aperture is 0.1852 in diameter.
- The formula of the aspheric surfaces is only an image in the text. The terms beta, gamma, delta
  and epsilon are taken as those of the powers 4, 6, 8 and 10. With them the rays on the axis meet
  within 0.0024 of the focal length.
- The second element with the number IV in the table is element IX.
- The table was read by an AI from the text of the patent and traced before it was taken.
