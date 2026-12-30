# Compact camera lens, 4 elements in 3 groups, stop behind, 33.6 mm, f/3.5

- lens: US5321555A/example
- source: US5321555A
- example: Numeric data
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 33.6323
- f_number: 3.5
- wavelength_um: 0.5461
- reading: AI

## Description

A short triplet for compact 35 mm cameras with the stop behind the last lens. The front lens is
cemented from two glasses. From the patent "Compact photographic objective of the triplet type
having improved chromatic and monochromatic characteristics".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), as the head of the table says. The number behind it
  is the Abbe number.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.0297 | 2.73 | 1.808109 / 46.34 |  |
| 2 | 39.1519 | 2.0219 | 1.81264 / 25.23 |  |
| 3 | 19.1519 | 0.7 | air |  |
| 4 | -43.8013 | 1.0051 | 1.65223 / 33.57 |  |
| 5 | 10.4692 | 0.8 | air |  |
| 6 | 20.7116 | 3.543 | 1.7167 / 42.89 |  |
| 7 | -24.0136 | 1.2 | air |  |
| 8 | infinity | 24.5165 | air | stop |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 33.6323 | mm | 0.135 | printed | list of paraxial data ("f' = 33.6323") |
| image | image distance from the stop |  | 24.5165 | mm | 0.0981 | printed | table, row "Stop" |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Misprint corrected:** radius 4 is printed as -40.8013. With -43.8013 the focal length is 33.626
  mm (printed 33.6323, 34.50 with the printed radius), the image is 24.53 mm behind the stop
  (printed 24.5165, 25.31 with the printed radius), the pupil magnification is 0.7296 (printed
  0.7290), and the picture is much sharper over the field.
- The text rounds the focal length to 35 mm. It also prints S' = 26.7165 for the distance from the
  last lens to the image; the table gives 1.2 + 24.5165 = 25.7165.
- Field: the lens is for 35 mm film. No angle is printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
