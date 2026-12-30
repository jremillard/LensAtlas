# Fisheye lens for day and night, 8 elements, 190 degrees, f/2.8

- lens: US8064149B2/embodiment-2
- source: US8064149B2
- example: Embodiment 2, table 2, in text.md
- type: fisheye lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: 2.8
- half_field_deg: 95
- wavelength_um: 0.5876
- reading: AI

## Description

A fisheye lens for security cameras from the patent "Fisheye lens". It works in visible and near
infrared light and sees 190 degrees. All faces are spheres and the glasses are catalog glasses.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 95 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.794 | 3.801 | 1.7724 / 49.61 | element 1 |
| 2 | 7.112 | 3.12 | air |  |
| 3 | 37.956 | 3.089 | 1.7724 / 49.61 | element 2 |
| 4 | 3.798 | 4.071 | air |  |
| 5 | -13.824 | 2.725 | 1.7616 / 26.56 | element 3 |
| 6 | -3.99 | 0.911 | 1.6967 / 55.53 | element 4 |
| 7 | -9.399 | 4.205 | air |  |
| 8 | infinity | 0.2 | air | stop |
| 9 | 5.358 | 2.011 | 1.5687 / 56.34 | element 5 |
| 10 | -4.515 | 0.39 | air |  |
| 11 | -3.527 | 0.842 | 1.8049 / 25.43 | element 6 |
| 12 | 7.737 | 0.169 | air |  |
| 13 | 15.055 | 1.731 | 1.6203 / 60.29 | element 7 |
| 14 | -4.573 | 0.2 | air |  |
| 15 | 8.965 | 1.539 | 1.6399 / 60.09 | element 8 |
| 16 | -20.109 | 1.986 | air |  |
| 17 | infinity | 3 | 1.5167 / 64.10 | filter |
| 18 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 1 | mm | 0.06 | printed | table 2 of text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length is not printed. The calculated one is 1.567 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
