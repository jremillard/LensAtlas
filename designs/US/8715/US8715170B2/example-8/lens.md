# Endoscope objective, 5 elements, 1.517 mm, f/4.352

- lens: US8715170B2/example-8
- source: US8715170B2
- example: Example 8, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.517
- f_number: 4.352
- half_field_deg: 41.53
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Medical Systems Corp. from the patent "Objective optical system
for endoscope". It has 5 elements with spherical surfaces only. The focal length is 1.517 mm at
f/4.352, with a half field of 41.53 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 33.1 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.53 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.55 | 1.7682 / 71.79 | plane plate |
| 2 | infinity | 0.2 | air |  |
| 3 | infinity | 0.099 | 1.7859 / 44.2 | element 1 |
| 4 | 0.8977 | 0.2283 | air |  |
| 5 | 3.1474 | 1.3514 | 1.883 / 40.76 | element 2 |
| 6 | infinity | 0.03 | air |  |
| 7 | infinity | 0.3 | 1.52134 / 74.98 | plane plate, stop |
| 8 | infinity | 0.04 | air |  |
| 9 | infinity | 0.6863 | 1.883 / 40.76 | element 3 |
| 10 | -1.7031 | 0.5296 | air |  |
| 11 | 19.3959 | 0.8 | 1.72916 / 54.68 | element 4 |
| 12 | -1.3121 | 0.7136 | 1.92286 / 18.9 | element 5 |
| 13 | -3.5198 | 1.2789 | air |  |
| 14 | infinity | 0.5 | 1.51633 / 64.14 | plane plate |
| 15 | infinity | 0.02 | 1.51 / 64.05 | plane plate |
| 16 | infinity | 0.7 | 1.61062 / 50.49 | plane plate |
| 17 | infinity | 0.025 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.517 | mm | 0.00607 | printed | Table 19 in text.md |
| bf | paraxial image distance from the last surface of the table | object at 33.1 mm | 0.025 | mm | 0.04 | printed | Table 19 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
