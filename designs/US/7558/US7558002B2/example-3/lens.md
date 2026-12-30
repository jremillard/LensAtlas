# Zoom projection lens, 14 elements, focal length 1 to 1.3, f/1.63 to 2.27

- lens: US7558002B2/example-3
- source: US7558002B2
- example: Table 5 in text.md
- type: zoom projection lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 1.3
- f_number: 1.63 to 2.27
- half_field_deg: 27.3 to 21.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Fujinon for a projector. The rows run from the screen side to the display.
It has 14 elements with spherical surfaces only. The focal length is 1 to 1.3 at f/1.63 to 2.27,
with a half field of 27.3 degrees at the wide end. The last block of glass stands for the prism and
the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 14. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d16 | d23 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.63 | 27.3 | 0.842 | 0.094 | 0.98 | 0.01 | 0.012 | -0.0006716273 |
| 2 | 1.3 | 2.27 | 21.4 | 0.455 | 0.338 | 0.41 | 0.501 | 0.234 | -0.001278556 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.135 | 0.296 | 1.7725 / 49.6 | element 1 |
| 2 | 7.386 | 0.01 | air |  |
| 3 | 2.109 | 0.069 | 1.6968 / 55.5 | element 2 |
| 4 | 0.923 | 0.449 | air |  |
| 5 | -2.51 | 0.053 | 1.62041 / 60.4 | element 3 |
| 6 | 1.688 | d6 | air |  |
| 7 | -4.843 | 0.057 | 1.84666 / 23.8 | element 4 |
| 8 | 1.538 | 0.344 | 1.7495 / 33.8 | element 5 |
| 9 | -2.805 | 0.007 | air |  |
| 10 | 2.541 | 0.239 | 1.83481 / 46.6 | element 6 |
| 11 | -3.774 | d11 | air |  |
| 12 | 1.059 | 0.072 | 1.6968 / 60.3 | element 7 |
| 13 | 0.772 | 0.121 | 1.68893 / 37.2 | element 8 |
| 14 | 1.003 | d14 | air |  |
| 15 | 44.014 | 0.067 | 1.6968 / 54.7 | element 9 |
| 16 | -3.015 | d16 | air |  |
| 17 | 2.167 | 0.049 | 1.51742 / 52.4 | element 10 |
| 18 | 1.202 | 0.172 | air |  |
| 19 | -0.728 | 0.046 | 1.80518 / 27.5 | element 11 |
| 20 | 2.442 | 0.313 | 1.43875 / 95 | element 12 |
| 21 | -1.014 | 0.01 | air |  |
| 22 | 13.127 | 0.304 | 1.6968 / 63.4 | element 13 |
| 23 | -1.332 | d23 | air |  |
| 24 | 1.946 | 0.232 | 1.834 / 42.7 | element 14 |
| 25 | infinity | 0.404 | air |  |
| 26 | infinity | 1.05 | 1.51633 / 64.1 | glass block or cover glass |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 5 in text.md |
| f_2 | focal length | position 2 | 1.3 | mm | 0.0052 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 14 is next to the place where the chief rays cross the axis at the first position, when
  the light falls on the display in the direction that gives the sharpest picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Corrected on 2026-12-30: the Abbe number of surface 5 is 60.4, not 63.4. The patent prints 63.4.
  The other lenses of this patent print 60.4 for the same index. Of 688 patents in LensAtlas with
  this index, 620 print an Abbe number within 0.25 of 60.4. The focus for blue and red light (486
  and 656 nm) then differs by 0.083 % of the focal length instead of 0.13 %.
