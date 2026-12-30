# Lens, 10 elements, 33 mm, f/4.55

- lens: US11415784B2/example-2
- source: US11415784B2
- example: Example 2, in text.md
- type: projection lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 33
- f_number: 4.55
- half_field_deg: 15.3
- wavelength_um: 0.5876
- reading: AI

## Description

A lens by Fujifilm from the patent "Imagaing optical system, projection display device, and imaging
apparatus". It has 10 elements with spherical surfaces only. The focal length is 33 mm at f/4.55,
with a half field of 15.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 300 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.1478 | 2.0145 | 1.7847 / 26.29 |  |
| 2 | -34.5217 | 0.2319 | air |  |
| 3 | -20.4667 | 0.571 | 1.673 / 38.15 |  |
| 4 | 11.1699 | 2.1594 | air |  |
| 5 | 11.6243 | 2.3304 | 1.618 / 63.33 |  |
| 6 | -22.1368 | 5.3942 | air |  |
| 7 | infinity | 1.7826 | air | stop |
| 8 | -7.2139 | 1.0087 | 1.65412 / 39.68 |  |
| 9 | 34.7652 | 0.6 | air |  |
| 10 | -23.9472 | 1.3188 | 1.497 / 81.54 |  |
| 11 | -9.2081 | 0.0435 | air |  |
| 12 | 40.287 | 2.942 | 1.618 / 63.33 |  |
| 13 | -11.8852 | 3.1821 | air |  |
| 14 | 51.8174 | 1.4493 | 1.80518 / 25.42 |  |
| 15 | -51.8174 | 1.2319 | air |  |
| 16 | -46.8435 | 0.15 | 1.8044 / 39.59 |  |
| 17 | 8 | 0.7225 | 1.8044 / 39.58 |  |
| 18 | 14.2038 | 2.087 | air |  |
| 19 | 15.7562 | 2.087 | 1.48749 / 70.24 |  |
| 20 | 55.9333 | 24.5278 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 33 | mm | 0.132 | printed | Table 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the last distance is printed 24.2578 and taken as 24.5278 (two digits
  exchanged). The printed focal length of 33.00 and back focus of 20.65 come out exactly from the
  table, and for the printed object distance of 300 the picture then lies 24.53 mm behind the last
  surface. As printed it is 0.27 mm out of focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
