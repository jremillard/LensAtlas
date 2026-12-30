# Pupil projection lens of a laser scanning microscope, 50 mm

- lens: US7869132B2/table-21
- source: US7869132B2
- example: Pupil projection lens, Table 21, in text.md
- type: laser scanning lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 50
- wavelength_um: 0.5876
- reading: AI

## Description

The lens behind the scanning mirrors of a laser scanning microscope by Olympus Corporation. It turns
the parallel light from the mirrors into a moving light spot in the plane of the intermediate image.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 55.64 in front of surface 1, as printed in the patent.
- Aperture: not given in the text. No expected value depends on it. Use F/10 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 169.5554 | 4.6279 | 1.7859 / 44.2 |  |
| 2 | 54.3199 | 7.5898 | 1.883 / 40.76 |  |
| 3 | -54.3199 | 0.8701 | air |  |
| 4 | 38.8719 | 8.1452 | 1.497 / 81.54 |  |
| 5 | -46.855 | 6.7568 | 1.78472 / 25.71 |  |
| 6 | 22.8518 | 3.2673 | air |  |
| 7 | 26.3894 | 9.2559 | 1.80518 / 25.43 |  |
| 8 | 62.8196 | 24.2689 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 24.2689 | mm | 0.15 | printed | Table 21 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the scanning mirror, the first surface of the printed table.
- The focal length is calculated from the table; the patent does not print it.
- The table was read by an AI from the text of the patent and traced before it was taken.
