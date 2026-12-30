# Zoom lens, 9 elements, 32.146 to 68 mm, f/3.49 to 5.58

- lens: US5721642A/embodiment-13
- source: US5721642A
- example: Embodiment 13 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 32.146 to 68
- f_number: 3.49 to 5.58
- half_field_deg: 32.47 to 17.605
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 9 elements with spherical
surfaces only. The focal length is 32.146 to 68 mm at f/3.49 to 5.58, with a half field of 32.47 to
17.605 degrees. The table gives 6 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image.

| position | focal length | object distance | F-number | half field (deg) | d6 | d11 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 36 | infinity | 3.49 | 32.47 | 24.21825 | 9.6206 | 43.87234 |
| 2 | 50 | infinity | 4.35 | 23.635 | 10.54825 | 10.9131 | 55.50504 |
| 3 | 68 | infinity | 5.58 | 17.605 | 1.00115 | 12.6165 | 70.83561 |
| 4 | 32.146 | 382.2888 | not given | not given | 29.34137 | 4.49748 | 43.87261 |
| 5 | 43.731 | 383.0336 | not given | not given | 15.4917 | 5.96965 | 55.50556 |
| 6 | 57.347 | 375.5467 | not given | not given | 6.16728 | 7.45037 | 70.83661 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.4521 | 1.5 | 1.6968 / 55.6 | element 1 |
| 2 | 15.8918 | 8.3 | air |  |
| 3 | -44.0087 | 1.1 | 1.74443 / 49.5 | element 2 |
| 4 | 81.9753 | 0.5 | air |  |
| 5 | 34.01 | 4.6 | 1.62588 / 35.7 | element 3 |
| 6 | -79.4645 | d6 | air |  |
| 7 | 21.0405 | 4 | 1.58913 / 61.1 | element 4 |
| 8 | -80 | 1 | 1.69895 / 30 | element 5 |
| 9 | 278.0934 | 1 | air |  |
| 10 | 17.5841 | 1 | 1.7495 / 35.2 | element 6 |
| 11 | 13.4967 | d11 | air |  |
| 12 | infinity | 0.5 | air | stop |
| 13 | 19.7452 | 4 | 1.67163 / 38.8 | element 7 |
| 14 | -111.4451 | 1 | air |  |
| 15 | -49.8231 | 6 | 1.71736 / 29.5 | element 8 |
| 16 | 19.0209 | 1 | air |  |
| 17 | 52.0805 | 4.5 | 1.60717 / 40.3 | element 9 |
| 18 | -59.7886 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Embodiment 13 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 13 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | Embodiment 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The near positions: the patent prints the distance from the object to the image plane. The object
  distance from surface 1 is calculated from it. The traced image then falls on the same plane as at
  infinity.
- The table was read by an AI from the text of the patent and traced before it was taken.
