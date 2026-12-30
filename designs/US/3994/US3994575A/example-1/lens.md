# Microfilm camera lens 54.4 mm, F/6, for 14 to 36 times smaller pictures

- lens: US3994575A/example-1
- source: US3994575A
- example: the only table
- type: microfilm
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: finite
- f_number: 6
- half_field_deg: 24.5
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a camera that takes large documents on microfilm, 14, 20, 24 or 36 times smaller. It has
nine lens elements, a filter in front and a cover plate behind. The lens itself does not change,
only its distances to the document and to the film. By 3M.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 10.
- F-number 6 (all positions).
- Half field: 24.5 degrees.
- Image plane at the printed distance, the last thickness.

| position | object distance | d20 |
|---|---|---|
| 1 | 775.7 | 43.786 |
| 2 | 1101.59 | 42.619 |
| 3 | 1319.5 | 42.167 |
| 4 | 1965 | 41.417 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 4 | 1.523 / 57 | filter of the glass GG-395 |
| 2 | infinity | 0.5 | air |  |
| 3 | 52.317 | 2.45 | 1.51742 / 52.3 |  |
| 4 | 23.982 | 14.47 | air |  |
| 5 | 24.69 | 5.88 | 1.51835 / 60.3 |  |
| 6 | 16.85 | 3.61 | air |  |
| 7 | 26.243 | 11.16 | 1.7570 / 47.9 |  |
| 8 | -27.309 | 2.98 | 1.52642 / 60.0 |  |
| 9 | 240.89 | 3.19 | air |  |
| 10 | infinity | 0.77 | air | stop |
| 11 | -42.191 | 1.14 | 1.72022 / 29.3 |  |
| 12 | 19.868 | 5.62 | 1.67003 / 47.2 |  |
| 13 | 47.991 | 1.75 | air |  |
| 14 | 67.586 | 2.29 | 1.67003 / 47.2 |  |
| 15 | infinity | 3.15 | 1.67000 / 57.3 |  |
| 16 | -22.259 | 7.82 | air |  |
| 17 | -17.305 | 1.04 | 1.67000 / 57.3 |  |
| 18 | -24.324 | 0.5 | air |  |
| 19 | infinity | 3.81 | 1.52300 / 58.6 | cover plate |
| 20 | infinity | d20 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 54.4 | mm | 0.05 | printed | the table |
| image_1 | distance from the last surface to the image | position 1 | 43.786 | mm | 0.02 | printed | table of the distances in text (6) |
| image_2 | distance from the last surface to the image | position 2 | 42.619 | mm | 0.02 | printed | table of the distances in text (6) |
| image_3 | distance from the last surface to the image | position 3 | 42.167 | mm | 0.02 | printed | table of the distances in text (6) |
| image_4 | distance from the last surface to the image | position 4 | 41.417 | mm | 0.02 | printed | table of the distances in text (6) |
| magnification_1 | magnification | position 1 | -0.07143 |  | 0.0005 | printed | table of the distances in text (6) |
| magnification_2 | magnification | position 2 | -0.05 |  | 0.0005 | printed | table of the distances in text (6) |
| magnification_3 | magnification | position 3 | -0.04167 |  | 0.0005 | printed | table of the distances in text (6) |
| magnification_4 | magnification | position 4 | -0.02778 |  | 0.0005 | printed | table of the distances in text (6) |

## Printed but not compared

- Distortion below 1 % at 36 times, contrast and ray curves: only as text or figures.

## Notes

- The object is the document.
- The patent names the glass of the filter, GG-395 of Schott, but not its index. Used here: 1.523 /
  57, a usual value for such clear filter glasses. It hardly matters: with 1.50 or 1.55 the image
  moves by less than 0.002 mm.
- The printed distances from object to image (895.616, 1220.34, 1437.8 and 2082.55 mm) are met too:
  the lens is 76.13 mm long, the sum of all printed thicknesses.
- The table was read by an AI from the text of the patent and traced before it was taken.
