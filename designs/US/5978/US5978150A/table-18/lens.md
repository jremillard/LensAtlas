# Zoom lens, 16 elements, 20.676 mm, f/3.5

- lens: US5978150A/table-18
- source: US5978150A
- example: Table 18, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.676
- f_number: 3.5
- half_field_deg: 20.68
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 16 elements with spherical
surfaces only. The focal length is 20.676 mm at f/3.5, with a half field of 20.68 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.6756 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 106.7959 | 2 | 1.804581 / 25.5 | element 1 |
| 2 | 52.62 | 7.5 | 1.61272 / 58.54 | element 2 |
| 3 | -863.5284 | 0.3 | air |  |
| 4 | 49.8381 | 5 | 1.61272 / 58.54 | element 3 |
| 5 | 135.6045 | 4.54497 | air |  |
| 6 | 79.4647 | 1.8 | 1.7335 / 51.09 | element 4 |
| 7 | 24.6165 | 6.8 | air |  |
| 8 | -67.4478 | 1.5 | 1.7335 / 51.09 | element 5 |
| 9 | 27.607 | 4.5 | 1.860741 / 23.01 | element 6 |
| 10 | 99.676 | 64.64386 | air |  |
| 11 | 241.5064 | 5 | 1.49782 / 82.52 | element 7 |
| 12 | -29.86 | 2 | 1.804581 / 25.2 | element 8 |
| 13 | -49.3631 | 0.3 | air |  |
| 14 | 54.6371 | 3.6 | 1.518601 / 69.98 | element 9 |
| 15 | -113.6091 | 2.43229 | air |  |
| 16 | infinity | 3.15047 | air | stop |
| 17 | 181.9856 | 1.5 | 1.620409 / 60.14 | element 10 |
| 18 | 47.3957 | 3 | air |  |
| 19 | -22.8011 | 1.5 | 1.6172 / 54.01 | element 11 |
| 20 | 23.897 | 3.6 | 1.804581 / 25.5 | element 12 |
| 21 | 164.2025 | 18.79476 | air |  |
| 22 | 2769.5356 | 3.5 | 1.76684 / 46.8 | element 13 |
| 23 | -37.7169 | 0.3 | air |  |
| 24 | 207.17 | 5 | 1.49782 / 82.52 | element 14 |
| 25 | -25.666 | 1.3 | 1.804581 / 25.5 | element 15 |
| 26 | -84.0862 | 0.3 | air |  |
| 27 | 57.6312 | 4 | 1.49782 / 82.52 | element 16 |
| 28 | -252.313 | 50.777901 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.67557 | mm | 0.0827 | printed | lens table of Table 18 in text.md |
| bf | paraxial focus from the last surface of the table |  | 51.2448 | mm | 0.205 | printed | lens table of Table 18 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 50.7779). The
  patent means something else, or the number was misread.
- The space after surface 5, 10, 15, 16, 21 of the patent is variable. The lens is given at one
  setting only, the first that the patent prints.
