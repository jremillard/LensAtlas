# Zoom lens, 6 elements, 6.15 to 17.5 mm, f/3.96 to 7.12

- lens: US5999329A/embodiment-1
- source: US5999329A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.15 to 17.5
- f_number: 3.96 to 7.12
- half_field_deg: 26.86 to 10.12
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 6
elements with spherical surfaces only. The focal length is 6.15 to 17.5 mm at f/3.96 to 7.12, with a
half field of 26.86 to 10.12 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d7 | d11 |
|---|---|---|---|---|---|---|
| 1 | 6.15 | 3.96 | 26.855 | 8.6312 | 1 | 2.8946 |
| 2 | 12 | 5.79 | 14.965 | 3.6397 | 1.4073 | 7.4786 |
| 3 | 17.5 | 7.12 | 10.12 | 1.35 | 2.0515 | 9.1243 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -148.3404 | 0.8 | 1.65426 / 58.44 | element 1 |
| 2 | 5.8096 | d2 | air |  |
| 3 | 12.731 | 1.1 | 1.70559 / 41.15 | element 2 |
| 4 | -10.6839 | 0.1 | air |  |
| 5 | 3.4331 | 1.3 | 1.48914 / 70.45 | element 3 |
| 6 | 26.6951 | 0.3 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -8.7256 | 0.8 | 1.85504 / 23.83 | element 4 |
| 9 | 3.2042 | 1.187 | air |  |
| 10 | -104.3257 | 1.3 | 1.56605 / 60.82 | element 5 |
| 11 | -4.7525 | d11 | air |  |
| 12 | -2289.1909 | 1.984 | 1.63003 / 35.74 | element 6 |
| 13 | -7.4666 | 0.5 | air |  |
| 14 | infinity | 3.05 | 1.51872 / 64.2 |  |
| 15 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.15 | mm | 0.0246 | printed | lens table of Embodiment 1 in text.md |
| ih_1 | image height of the chief ray, magnitude | 26.855 deg, position 1 | 3 | mm | 0.06 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 12 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 17.5 | mm | 0.07 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Index: The text says that the refractive index is at the e line.
- **Corrected misprint:** the radius of surface 12 is -2289.1909, not 2289.1909; the minus sign is
  missing in the patent. With the minus sign the last lens group has 11.886 mm, as printed, and the
  focal lengths of all three positions are 6.150, 12.000 and 17.500, as printed. As printed the
  group has 11.817 mm. No other single change does this.
