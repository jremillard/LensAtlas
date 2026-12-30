# Fisheye lens for day and night, 7 elements, 190 degrees, f/2.8

- lens: US8064149B2/embodiment-1
- source: US8064149B2
- example: Embodiment 1, table 1, in text.md
- type: fisheye lens
- elements: 7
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
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 95 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.793 | 6.806 | 1.8346 / 42.72 | element 1 |
| 2 | 5.801 | 3.26 | air |  |
| 3 | -52.565 | 1.196 | 1.8346 / 42.72 | element 2 |
| 4 | 5.511 | 3.743 | air |  |
| 5 | -151.239 | 6.159 | 1.7845 / 25.68 | element 3 |
| 6 | -9.068 | 6.657 | air |  |
| 7 | infinity | 0.2 | air | stop |
| 8 | 6.509 | 1.387 | 1.5813 / 40.74 | element 4 |
| 9 | -4.943 | 0.185 | air |  |
| 10 | -3.771 | 0.987 | 1.8049 / 25.43 | element 5 |
| 11 | 7.223 | 0.193 | air |  |
| 12 | 15.973 | 1.686 | 1.6179 / 63.37 | element 6 |
| 13 | -3.94 | 0.197 | air |  |
| 14 | 12.913 | 1.368 | 1.6179 / 63.37 | element 7 |
| 15 | -17.252 | 1.981 | air |  |
| 16 | infinity | 3 | 1.5167 / 64.10 | filter |
| 17 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 1 | mm | 0.06 | printed | table 1 of text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length is not printed. The calculated one is 1.520 mm.
- The patent gives an image height of 2.35 mm for 90 degrees. The trace gives 2.22 mm at 88 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
