# Endoscope objective that focuses from far to near by moving lenses, 9 elements, 0.994 mm, f/8.71

- lens: US11662566B2/example-5
- source: US11662566B2
- example: Example 5, in text.md
- type: endoscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.994
- f_number: 8.71
- half_field_deg: 80.4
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
| 1 | 13.5 | 1.31 | 0.17 | 0.17 | 1.43 | 8.71 | 80.4 |
| 2 | 1.75 | 0.25 | 1.23 | 0.86 | 0.73 | 11.79 | 29.3 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.35 | 1.88299/40.78 |  |
| 2 | 1.2496 | 0.59 | air |  |
| 3 | infinity | 0.3 | 2.00100/29.13 | plane-parallel plate |
| 4 | infinity | 1.01 | air |  |
| 5 | -9.9601 | 0.4 | 2.00100/29.13 |  |
| 6 | 1.7105 | 0.88 | 1.51742/52.43 |  |
| 7 | -1.7105 | d7 | air |  |
| 8 | 5.4888 | 0.68 | 1.59522/67.73 |  |
| 9 | -2.3793 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | infinity | 0.72 | 1.89286/20.36 |  |
| 12 | -0.9525 | 0.25 | 1.95375/32.32 |  |
| 13 | 2.438 | d13 | air |  |
| 14 | 2.8578 | 1.05 | 1.43875/94.66 |  |
| 15 | -2.8578 | 0.1 | air |  |
| 16 | 3.3386 | 1.31 | 1.43875/94.66 |  |
| 17 | -1.9004 | 0.35 | 1.94595/17.98 |  |
| 18 | -4.9136 | 1.2409 | air |  |
| 19 | infinity | 3.2 | 1.88299/40.78 | plane-parallel plate |
| 20 | infinity | 0.4 | 1.47144/65.41 | cover glass of the sensor, plane-parallel plate |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.994 | mm | 0.00398 | printed | specifications of Example 5 in text.md |
| f_2 | focal length | position 2 | 1.778 | mm | 0.00711 | printed | specifications of Example 5 in text.md |
| magnification_1 | magnification | position 1 | -0.0679 |  | 0.000272 | printed | specifications of Example 5 in text.md |
| magnification_2 | magnification | position 2 | -0.658 |  | 0.00263 | printed | specifications of Example 5 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- F-numbers: as printed; they are read as the F-numbers of the light at the image, for the object at
  the given distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
