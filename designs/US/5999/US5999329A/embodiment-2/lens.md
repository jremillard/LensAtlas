# Zoom lens, 6 elements, 6.15 to 17.5 mm, f/4.06 to 6.03

- lens: US5999329A/embodiment-2
- source: US5999329A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.15 to 17.5
- f_number: 4.06 to 6.03
- half_field_deg: 26.86 to 10.05
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 6
elements with spherical surfaces only. The focal length is 6.15 to 17.5 mm at f/4.06 to 6.03, with a
half field of 26.86 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is that of the d
  line.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d6 | d11 |
|---|---|---|---|---|---|---|
| 1 | 6.15 | 4.06 | 26.86 | 8.7411 | 0.3 | 1.7327 |
| 2 | 12 | 5.5 | 14.4 | 3.6951 | 0.6481 | 6.4305 |
| 3 | 17.5 | 6.03 | 10.055 | 1.35 | 1.2179 | 8.2059 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -98.6373 | 0.8 | 1.62286 / 60.35 | element 1 |
| 2 | 5.8183 | d2 | air |  |
| 3 | 9.942 | 1.1 | 1.74794 / 44.87 | element 2 |
| 4 | -14.0696 | 0.1 | air |  |
| 5 | 3.4819 | 1.3 | 1.48914 / 70.45 | element 3 |
| 6 | 30.2893 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | -9.5762 | 0.8 | 1.85504 / 23.83 | element 4 |
| 9 | 2.9353 | 1.6 | air |  |
| 10 | 20.7127 | 1.5 | 1.51872 / 64.2 | element 5 |
| 11 | -6.1187 | d11 | air |  |
| 12 | 202.5966 | 1.9 | 1.65223 / 33.84 | element 6 |
| 13 | -8.0173 | 0.5 | air |  |
| 14 | infinity | 3.05 | 1.51872 / 64.2 |  |
| 15 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.15 | mm | 0.0246 | printed | lens table of Embodiment 2 in text.md |
| ih_1 | image height of the chief ray, magnitude | 26.86 deg, position 1 | 3 | mm | 0.06 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 12 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 17.5 | mm | 0.07 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Index: the glasses are in the glass catalogs with this index at the e line (546.1 nm), none at the
  d line: 1.62286 / 60.35 is the glass with 1.62041 at the d line. The aberration plots of the
  patent are for the e line too.
