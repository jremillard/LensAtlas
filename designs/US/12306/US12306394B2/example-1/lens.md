# Endoscope objective, 4 elements, 1 mm, f/4.2523

- lens: US12306394B2/example-1
- source: US12306394B2
- example: Example 1, in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 4.2523
- half_field_deg: 64.2253
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Corporation from the patent "Objective optical system, method of
manufacturing objective optical system image pickup apparatus, and endoscope". It has 4 elements
with spherical surfaces only. The focal length is 1 mm at f/4.2523, with a half field of 64.2253
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 18.8213 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 64.2253 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.0359 | 1.7682 / 71.79 | plane plate |
| 2 | infinity | 0.3227 | 1.883 / 40.76 | element 1 |
| 3 | 0.8281 | 0.6005 | air |  |
| 4 | 3.8216 | 1.8642 | 1.67003 / 47.23 | element 2 |
| 5 | -1.5344 | 0.0896 | air |  |
| 6 | infinity | 0.0538 | air | stop |
| 7 | infinity | 1.0755 | 1.521 / 65.13 | plane plate |
| 8 | infinity | 0.2151 | air |  |
| 9 | 2.8071 | 1.2727 | 1.72916 / 54.68 | element 3 |
| 10 | -1.3265 | 0.4123 | 1.92286 / 18.9 | element 4 |
| 11 | -3.7374 | 0.5859 | air |  |
| 12 | infinity | 0.5915 | 1.51633 / 64.14 | plane plate |
| 13 | infinity | 0.0179 | 1.513 / 64 | plane plate |
| 14 | infinity | 0.717 | 1.61062 / 50.49 | plane plate |
| 15 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.003 | printed | Various data of Example 1 in text.md |
| bf | paraxial image distance from the last surface of the table | object at 18.8213 mm | 0 | mm | 0.02 | printed | Various data of Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Half image height as printed: 0.9285 mm.
- The front lens is a plate of sapphire (surface 1) with a glass lens cemented to it.
- Example 2 of the patent is the same lens; only the thicknesses of the two cemented front plates
  differ (0.2061 and 0.1524 mm).
- The table was read by an AI from the text of the patent and traced before it was taken.
