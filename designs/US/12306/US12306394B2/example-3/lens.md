# Endoscope objective, 9 elements, 1 mm, f/3.9344

- lens: US12306394B2/example-3
- source: US12306394B2
- example: Example 3, in text.md
- type: endoscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 3.9344
- half_field_deg: 79.5
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Corporation from the patent "Objective optical system, method of
manufacturing objective optical system image pickup apparatus, and endoscope". It has 9 elements
with spherical surfaces only. The focal length is 1 mm at f/3.9344, with a half field of 79.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 22.0695 from surface 1.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 79.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.0736 | 1.7682 / 71.79 | plane plate |
| 2 | infinity | 0.4414 | 1.883 / 40.76 | element 1 |
| 3 | 1.792 | 1.8538 | air |  |
| 4 | infinity | 0.5885 | 1.494 / 75.01 | plane plate |
| 5 | infinity | 0.4414 | air |  |
| 6 | -10.8567 | 0.515 | 1.883 / 40.76 | element 2 |
| 7 | 2.0319 | 2.3541 | 1.84666 / 23.78 | element 3 |
| 8 | infinity | 0.9269 | air |  |
| 9 | 2.1246 | 1.0299 | 1.48749 / 70.23 | element 4 |
| 10 | 2.1849 | 1.7508 | air |  |
| 11 | infinity | 0.0883 | air | stop |
| 12 | 3.8563 | 1.1182 | 1.63854 / 55.38 | element 5 |
| 13 | -1.6508 | 0.4414 | 1.883 / 40.76 | element 6 |
| 14 | infinity | 0.7209 | 1.69895 / 30.13 | element 7 |
| 15 | -3.4414 | 0.0441 | air |  |
| 16 | 6.8607 | 1.0593 | 1.48749 / 70.23 | element 8 |
| 17 | -3.5885 | 0.5002 | 1.95906 / 17.47 | element 9 |
| 18 | -6.4384 | 0.5468 | air |  |
| 19 | infinity | 0.1471 | 2.2089 / 21.93 | plane plate |
| 20 | infinity | 0.2943 | 1.51633 / 64.14 | plane plate |
| 21 | infinity | 0.3604 | air |  |
| 22 | infinity | 2.0789 | 1.63854 / 55.38 | plane plate |
| 23 | infinity | 0.0207 | 1.51975 / 64 | plane plate |
| 24 | infinity | 1.9378 | 1.63854 / 55.38 | plane plate |
| 25 | infinity | 1.1742 | 1.63854 / 55.38 | plane plate |
| 26 | infinity | 0.0177 | 1.51975 / 64 | plane plate |
| 27 | infinity | 0.515 | 1.5051 / 63.26 | plane plate |
| 28 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.003 | printed | Various data of Example 3 in text.md |
| bf | paraxial image distance from the last surface of the table | object at 22.0695 mm | 0 | mm | 0.02 | printed | Various data of Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Half image height as printed: 0.9681 mm.
- The front lens is a plate of sapphire (surface 1) with a glass lens cemented to it.
- Example 4 of the patent is the same lens; only the thicknesses of the two cemented front plates
  differ (0.2943 and 0.2207 mm).
- The table was read by an AI from the text of the patent and traced before it was taken.
