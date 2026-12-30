# Endoscope objective that focuses from far to near by moving lenses, 9 elements, 1.143 mm, f/9.09

- lens: US11662566B2/example-1
- source: US11662566B2
- example: Example 1, in text.md
- type: endoscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.143
- f_number: 9.09
- half_field_deg: 70.1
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
| 1 | 13.5 | 1.18 | 0.17 | 0.17 | 1.45 | 9.09 | 70.1 |
| 2 | 1.78 | 0.24 | 1.1 | 0.91 | 0.71 | 12.2 | 29.6 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.38 | 1.88299/40.78 |  |
| 2 | 1.2133 | 0.57 | air |  |
| 3 | infinity | 0.3 | 2.00100/29.13 | plane-parallel plate |
| 4 | infinity | 0.68 | air |  |
| 5 | -5.6718 | 0.36 | 1.91082/35.25 |  |
| 6 | 1.5928 | 1.02 | 1.48749/70.24 |  |
| 7 | -1.5928 | d7 | air |  |
| 8 | 2.6867 | 0.72 | 1.49700/81.54 |  |
| 9 | -2.6867 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | infinity | 0.69 | 1.89286/20.36 |  |
| 12 | -1.026 | 0.25 | 1.95375/32.32 |  |
| 13 | 2.5839 | d13 | air |  |
| 14 | 2.7027 | 0.93 | 1.49700/81.54 |  |
| 15 | -5.149 | 0.13 | air |  |
| 16 | 3.2319 | 1.4 | 1.43875/94.66 |  |
| 17 | -1.8159 | 0.35 | 1.94595/17.98 |  |
| 18 | -4.8192 | 1.2757 | air |  |
| 19 | infinity | 3.2 | 1.88299/40.78 | plane-parallel plate |
| 20 | infinity | 0.4 | 1.47144/65.41 | cover glass of the sensor, plane-parallel plate |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.143 | mm | 0.00457 | printed | specifications of Example 1 in text.md |
| f_2 | focal length | position 2 | 1.87 | mm | 0.00748 | printed | specifications of Example 1 in text.md |
| magnification_1 | magnification | position 1 | -0.0785 |  | 0.000314 | printed | specifications of Example 1 in text.md |
| magnification_2 | magnification | position 2 | -0.7287 |  | 0.00291 | printed | specifications of Example 1 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- F-numbers: as printed; they are read as the F-numbers of the light at the image, for the object at
  the given distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
