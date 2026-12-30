# Endoscope objective that focuses from far to near by moving lenses, 9 elements, 1.123 mm, f/7.93

- lens: US11662566B2/example-4
- source: US11662566B2
- example: Example 4, in text.md
- type: endoscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.123
- f_number: 7.93
- half_field_deg: 70.4
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective that focuses from far to near by moving lenses from the patent "Objective
lens for endoscope and endoscope" by FUJIFILM Corporation. It has 9 lens elements. At the near
setting it magnifies about ten times more, for a close look at tissue.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 10.
- Aperture: see the table.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | object distance | d7 | d9 | d10 | d13 | F-number | half field (deg) |
|---|---|---|---|---|---|---|---|
| 1 | 20.2 | 1.06 | 0.17 | 0.17 | 1.33 | 7.93 | 70.4 |
| 2 | 1.37 | 0.15 | 1.08 | 1.17 | 0.34 | 11.7 | 26.1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.45 | 1.88299/40.78 |  |
| 2 | 1.312 | 0.6067 | air |  |
| 3 | infinity | 0.3746 | 2.00100/29.13 | plane-parallel plate |
| 4 | infinity | 0.6011 | air |  |
| 5 | -4.5141 | 0.297 | 1.88299/40.78 |  |
| 6 | 1.234 | 1.0168 | 1.43875/94.66 |  |
| 7 | -1.435 | d7 | air |  |
| 8 | 2.5306 | 0.7025 | 1.49700/81.54 |  |
| 9 | -2.2042 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -24.1097 | 0.6869 | 1.78472/25.68 |  |
| 12 | -0.853 | 0.351 | 1.88299/40.78 |  |
| 13 | 3.0564 | d13 | air |  |
| 14 | 2.2523 | 0.8899 | 1.49700/81.54 |  |
| 15 | -6.2542 | 0.2909 | air |  |
| 16 | 4.6632 | 1.2329 | 1.43875/94.66 |  |
| 17 | -1.45 | 0.467 | 1.92286/18.90 |  |
| 18 | -3.2666 | 1.2175 | air |  |
| 19 | infinity | 3.2 | 1.88299/40.78 | plane-parallel plate |
| 20 | infinity | 0.4 | 1.47144/65.41 | cover glass of the sensor, plane-parallel plate |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.123 | mm | 0.00449 | printed | specifications of Example 4 in text.md |
| f_2 | focal length | position 2 | 1.948 | mm | 0.00779 | printed | specifications of Example 4 in text.md |
| magnification_1 | magnification | position 1 | -0.0527 |  | 0.000211 | printed | specifications of Example 4 in text.md |
| magnification_2 | magnification | position 2 | -0.9165 |  | 0.00367 | printed | specifications of Example 4 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- F-numbers: as printed; they are read as the F-numbers of the light at the image, for the object at
  the given distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
