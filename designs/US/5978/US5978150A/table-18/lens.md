# Zoom lens, 16 elements, 20.676 mm, f/3.5 to 4.2

- lens: US5978150A/table-18
- source: US5978150A
- example: Table 18, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 20.676
- f_number: 3.5 to 4.2
- half_field_deg: not given
- magnification: -0.0226 to -0.1356
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 16 elements with spherical
surfaces only. The focal length is 20.676 mm at f/3.5 to 4.2. It is used at a magnification of
-0.0226 to -0.1356. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 850.0002 from surface 1.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | magnification | d5 | d10 | d15 | d16 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 20.6756 | 3.5 | -0.0226 | 4.54497 | 64.64386 | 2.43229 | 3.15047 | 18.79476 |
| 2 | not given | 4.2 | -0.1356 | 31.92859 | 7.82052 | 31.87202 | 9.27069 | 12.67454 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 106.7959 | 2 | 1.804581 / 25.5 | element 1 |
| 2 | 52.62 | 7.5 | 1.61272 / 58.54 | element 2 |
| 3 | -863.5284 | 0.3 | air |  |
| 4 | 49.8381 | 5 | 1.61272 / 58.54 | element 3 |
| 5 | 135.6045 | d5 | air |  |
| 6 | 79.4647 | 1.8 | 1.7335 / 51.09 | element 4 |
| 7 | 24.6165 | 6.8 | air |  |
| 8 | -67.4478 | 1.5 | 1.7335 / 51.09 | element 5 |
| 9 | 27.607 | 4.5 | 1.860741 / 23.01 | element 6 |
| 10 | 99.676 | d10 | air |  |
| 11 | 241.5064 | 5 | 1.49782 / 82.52 | element 7 |
| 12 | -29.86 | 2 | 1.804581 / 25.2 | element 8 |
| 13 | -49.3631 | 0.3 | air |  |
| 14 | 54.6371 | 3.6 | 1.518601 / 69.98 | element 9 |
| 15 | -113.6091 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 181.9856 | 1.5 | 1.620409 / 60.14 | element 10 |
| 18 | 47.3957 | 3 | air |  |
| 19 | -22.8011 | 1.5 | 1.6172 / 54.01 | element 11 |
| 20 | 23.897 | 3.6 | 1.804581 / 25.5 | element 12 |
| 21 | 164.2025 | d21 | air |  |
| 22 | 2769.5356 | 3.5 | 1.76684 / 46.8 | element 13 |
| 23 | -37.7169 | 0.3 | air |  |
| 24 | 207.17 | 5 | 1.49782 / 82.52 | element 14 |
| 25 | -25.666 | 1.3 | 1.804581 / 25.5 | element 15 |
| 26 | -84.0862 | 0.3 | air |  |
| 27 | 57.6312 | 4 | 1.49782 / 82.52 | element 16 |
| 28 | -252.313 | 51.2448 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.6756 | mm | 0.0827 | printed | lens table of Table 18 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The printed magnification at the short end, -0.226, is a misprint for -0.0226, which follows
  from the object distance.
