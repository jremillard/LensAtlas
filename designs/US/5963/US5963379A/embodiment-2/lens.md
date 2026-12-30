# Zoom lens, 7 elements, 28.5 to 58.8 mm, f/3.5 to 5.3

- lens: US5963379A/embodiment-2
- source: US5963379A
- example: TABLE 2 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.5 to 58.8
- f_number: 3.5 to 5.3
- half_field_deg: 32.2 to 16.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Compact zoom lens". It has 7 elements with
spherical surfaces only. The focal length is 28.5 to 58.8 mm at f/3.5 to 5.3, with a half field of
32.2 to 16.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d18 |
|---|---|---|---|---|---|
| 1 | 28.5 | 3.5 | 32.2 | 21.91312 | 38.221439 |
| 2 | 42 | not given | not given | 8.9667 | 48.11201 |
| 3 | 58.8 | 5.3 | 16.2 | 1.15774 | 60.42022 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2.6 | air |  |
| 2 | infinity | 2 | 1.516806 / 64.1 |  |
| 3 | infinity | 1 | air |  |
| 4 | 24.0425 | 1.5 | 1.80384 / 33.89 | element 1 |
| 5 | 14.4776 | 6.5 | air |  |
| 6 | -493.4806 | 1.5 | 1.79631 / 40.9 | element 2 |
| 7 | 24.4045 | 1 | air |  |
| 8 | 21.5255 | 3.5 | 1.804581 / 25.5 | element 3 |
| 9 | 93.0678 | d9 | air |  |
| 10 | infinity | 0.5 | air | stop |
| 11 | 36.5796 | 2.5 | 1.61272 / 58.54 | element 4 |
| 12 | -83.1097 | 0.1 | air |  |
| 13 | 14.259 | 5.3 | 1.61272 / 58.54 | element 5 |
| 14 | 64.5858 | 1.2 | air |  |
| 15 | -67.7805 | 1.2 | 1.7552 / 27.61 | element 6 |
| 16 | 13.9476 | 1.7 | air |  |
| 17 | 320.0662 | 2.5 | 1.60342 / 38.03 | element 7 |
| 18 | -20.4228 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.5 | mm | 0.114 | printed | TABLE 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 38.221439 | mm | 0.171 | printed | TABLE 2 in text.md |
| f_2 | focal length | position 2 | 42 | mm | 0.168 | printed | TABLE 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 48.11201 | mm | 0.252 | printed | TABLE 2 in text.md |
| f_3 | focal length | position 3 | 58.8 | mm | 0.235 | printed | TABLE 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 60.42022 | mm | 0.3528 | printed | TABLE 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The largest focal length is printed as 55.8 in the heading and as 58.8 in the table. The table is
  right.
- Surfaces 2 and 3 are a filter in front of the lens. Surface 1 is printed as (FL) and has no glass;
  it is probably the rim of the filter mount.
- The patent also prints the spaces for a near object; they are in text.md.
- The radius of surface 6 is printed as 493.4806. Used here: -493.4806, as in the first embodiment
  (-493.480). All printed focal lengths and back focal lengths then follow.
- The table was read by an AI from the text of the patent and traced before it was taken.
