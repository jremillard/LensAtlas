# Endoscope objective that focuses from far to near by moving lenses, 9 elements, 1.113 mm, f/9.07

- lens: US11662566B2/example-3
- source: US11662566B2
- example: Example 3, in text.md
- type: endoscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.113
- f_number: 9.07
- half_field_deg: 69.8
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
| 1 | 10.4 | 1.06 | 0.19 | 0.17 | 1.44 | 9.07 | 69.8 |
| 2 | 1.24 | 0.15 | 1.1 | 1.25 | 0.37 | 13.82 | 25.3 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.35 | 1.88299/40.78 |  |
| 2 | 1.5057 | 0.6165 | air |  |
| 3 | infinity | 0.35 | 2.00100/29.13 | plane-parallel plate |
| 4 | infinity | 0.6604 | air |  |
| 5 | -2.4474 | 0.4 | 1.88299/40.78 |  |
| 6 | 1.3641 | 0.9738 | 1.49700/81.54 |  |
| 7 | -1.423 | d7 | air |  |
| 8 | 2.5845 | 0.6853 | 1.49700/81.54 |  |
| 9 | -2.3861 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -15.5744 | 0.6185 | 1.92286/18.90 |  |
| 12 | -1.4252 | 0.36 | 1.91082/35.25 |  |
| 13 | 2.3841 | d13 | air |  |
| 14 | 2.6161 | 0.966 | 1.43875/94.66 |  |
| 15 | -3.1116 | 0.1291 | air |  |
| 16 | 4.8811 | 1.3804 | 1.43875/94.66 |  |
| 17 | -1.6182 | 0.35 | 1.92286/18.90 |  |
| 18 | -3.7717 | 1.282 | air |  |
| 19 | infinity | 3.2 | 1.88299/40.78 | plane-parallel plate |
| 20 | infinity | 0.4 | 1.47144/65.41 | cover glass of the sensor, plane-parallel plate |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.113 | mm | 0.00445 | printed | specifications of Example 3 in text.md |
| f_2 | focal length | position 2 | 1.954 | mm | 0.00782 | printed | specifications of Example 3 in text.md |
| magnification_1 | magnification | position 1 | -0.0963 |  | 0.000385 | printed | specifications of Example 3 in text.md |
| magnification_2 | magnification | position 2 | -0.9668 |  | 0.00387 | printed | specifications of Example 3 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- F-numbers: as printed; they are read as the F-numbers of the light at the image, for the object at
  the given distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
