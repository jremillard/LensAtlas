# Endoscope objective that focuses from far to near by moving lenses, 9 elements, 1.136 mm, f/9.05

- lens: US11662566B2/example-2
- source: US11662566B2
- example: Example 2, in text.md
- type: endoscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.136
- f_number: 9.05
- half_field_deg: 70.2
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
| 1 | 18.95 | 1.05 | 0.17 | 0.17 | 1.37 | 9.05 | 70.2 |
| 2 | 1.93 | 0.15 | 1.07 | 0.92 | 0.62 | 12.31 | 29.1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.35 | 1.88299/40.78 |  |
| 2 | 1.4691 | 0.59 | air |  |
| 3 | infinity | 0.3 | 2.00100/29.13 | plane-parallel plate |
| 4 | infinity | 0.66 | air |  |
| 5 | -3.6492 | 0.39 | 1.88299/40.78 |  |
| 6 | 1.2133 | 1.07 | 1.49700/81.54 |  |
| 7 | -1.5391 | d7 | air |  |
| 8 | 3.1244 | 0.69 | 1.49700/81.54 |  |
| 9 | -2.1743 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | infinity | 0.64 | 1.92286/18.90 |  |
| 12 | -1.3023 | 0.25 | 1.95375/32.32 |  |
| 13 | 2.2754 | d13 | air |  |
| 14 | 2.7824 | 1.23 | 1.43875/94.66 |  |
| 15 | -3.5051 | 0.1 | air |  |
| 16 | 2.9348 | 1.31 | 1.43875/94.66 |  |
| 17 | -1.9932 | 0.35 | 1.92286/18.90 |  |
| 18 | -6.1308 | 1.2426 | air |  |
| 19 | infinity | 3.2 | 1.88299/40.78 | plane-parallel plate |
| 20 | infinity | 0.4 | 1.47144/65.41 | cover glass of the sensor, plane-parallel plate |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.136 | mm | 0.00454 | printed | specifications of Example 2 in text.md |
| f_2 | focal length | position 2 | 1.9 | mm | 0.0076 | printed | specifications of Example 2 in text.md |
| magnification_1 | magnification | position 1 | -0.0566 |  | 0.000226 | printed | specifications of Example 2 in text.md |
| magnification_2 | magnification | position 2 | -0.6816 |  | 0.00273 | printed | specifications of Example 2 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- F-numbers: as printed; they are read as the F-numbers of the light at the image, for the object at
  the given distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
