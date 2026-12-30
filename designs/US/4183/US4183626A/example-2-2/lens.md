# Telephoto lens, 8 elements, 1000 mm, f/8

- lens: US4183626A/example-2-2
- source: US4183626A
- example: Example 2.2 in text.md
- type: telephoto lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1000
- f_number: 8
- half_field_deg: 8.6
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Pilkington P. E. Limited from the patent "Lenses". It has 8 elements with
spherical surfaces only. The focal length is 1000 mm at f/8, with a half field of 8.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 64.2 behind surface 8, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 8.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 587.841 | 15.876 | 1.60311 / 60.6 | element 1 |
| 2 | infinity | 0.937 | air |  |
| 3 | 363.944 | 23.204 | 1.60311 / 60.6 | element 2 |
| 4 | -501.857 | 11.015 | 1.55115 / 49.68 | element 3 |
| 5 | 414.214 | 0.937 | air |  |
| 6 | 264.645 | 21.006 | 1.60311 / 60.6 | element 4 |
| 7 | -711.612 | 10.312 | 1.55115 / 49.68 | element 5 |
| 8 | 378.02 | 71.381 | air |  |
| 9 | -2216.861 | 12.945 | 1.60311 / 60.6 | element 6 |
| 10 | -253.494 | 8.906 | 1.6134 / 44.3 | element 7 |
| 11 | 218.971 | 184.053 | air |  |
| 12 | -3684.069 | 15.876 | 1.64831 / 33.84 | element 8 |
| 13 | -544.492 | 569.827 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1000 | mm | 4 | printed | Example 2.2 in text.md |
| bf | paraxial focus from the last surface |  | 569.827 | mm | 0.1 | printed | Example 2.2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed "degrees field of view" (17.2) is read as the full field.
- Radius 12 is printed as -3864.069. Used: -3684.069 (two digits changed places). The focal length
  becomes 999.98 instead of 995.36 (printed 1000) and the image distance 569.90 instead of 567.22
  (printed 569.827).
- The table was read by an AI from the text of the patent and traced before it was taken.
