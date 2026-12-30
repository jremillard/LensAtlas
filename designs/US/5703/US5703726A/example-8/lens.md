# Camera lens, 5 elements, 5.4 mm, f/2.84

- lens: US5703726A/example-8
- source: US5703726A
- example: Example 8 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.4
- f_number: 2.84
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Eastman Kodak Company from the patent "Reverse telephoto lens". It has 5 elements
with spherical surfaces only. The focal length is 5.4 mm at f/2.84, with a half field of 30 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.28 | 1.5 | 1.56384 / 60.8 | element 1 |
| 2 | 4.7 | 4.2 | air |  |
| 3 | -22.94 | 4 | 1.6968 / 55.5 | element 2 |
| 4 | -7.68 | 6.77 | air |  |
| 5 | infinity | 2.72 | air | stop |
| 6 | 6.62 | 2.05 | 1.6968 / 55.5 | element 3 |
| 7 | -35.09 | 0.75 | air |  |
| 8 | -20.53 | 1.5 | 1.80518 / 25.4 | element 4 |
| 9 | 4.41 | 0.74 | air |  |
| 10 | 7.92 | 2 | 1.7725 / 49.6 | element 5 |
| 11 | -7.92 | 1.56 | air |  |
| 12 | infinity | 3.02 | 1.5443 / 70.2 | blur filter |
| 13 | infinity | 1.5 | air |  |
| 14 | infinity | 0.76 | 1.53338 / 61.3 | cover glass |
| 15 | infinity | 0.78 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.4 | mm | 0.0216 | printed | Example 8 in text.md |
| bf | paraxial focus from the last surface |  | 0.78 | mm | 0.03 | printed | Example 8 in text.md |
| bf_glassfree | paraxial focus from surface 11 without the plates behind it | surfaces 1 to 11 only | 6.28 | mm | 0.03 | printed | Example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 12 to 15 are the blur filter and the cover glass of the sensor.
- The printed back focal length of 6.28 mm counts from surface 11, without the filter and the cover
  glass; it follows from the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
