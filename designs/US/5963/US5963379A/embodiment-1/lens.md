# Zoom lens, 7 elements, 28.5 to 58.8 mm, f/3.5 to 5.3

- lens: US5963379A/embodiment-1
- source: US5963379A
- example: TABLE 1 in text.md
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
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d18 |
|---|---|---|---|---|---|
| 1 | 28.5 | 3.5 | 32.2 | 21.76423 | 38.40663 |
| 2 | 42 | not given | not given | 8.81781 | 48.29715 |
| 3 | 58.8 | 5.3 | 16.2 | 1.00885 | 60.60537 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2.6 | air |  |
| 2 | infinity | 2 | 1.5168 / 64.1 |  |
| 3 | infinity | 1 | air |  |
| 4 | 24.0425 | 1.5 | 1.80384 / 33.89 | element 1 |
| 5 | 14.4776 | 6.5 | air |  |
| 6 | -493.48 | 1.5 | 1.79631 / 40.9 | element 2 |
| 7 | 24.4045 | 1 | air |  |
| 8 | 21.5255 | 3.5 | 1.804581 / 25.5 | element 3 |
| 9 | 93.0678 | d9 | air |  |
| 10 | 34.4403 | 2.2 | 1.6968 / 55.6 | element 4 |
| 11 | -227.8123 | 0.1 | air |  |
| 12 | 14.2791 | 3.2 | 1.61272 / 58.54 | element 5 |
| 13 | 106.7461 | 1.2 | air |  |
| 14 | infinity | 1.2 | air | stop |
| 15 | -63.5976 | 1.2 | 1.7552 / 27.61 | element 6 |
| 16 | 13.6618 | 1.6 | air |  |
| 17 | 225.289 | 3.3 | 1.60342 / 38.03 | element 7 |
| 18 | -20.6444 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.5 | mm | 0.114 | printed | TABLE 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 38.40663 | mm | 0.171 | printed | TABLE 1 in text.md |
| f_2 | focal length | position 2 | 42 | mm | 0.168 | printed | TABLE 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 48.29715 | mm | 0.252 | printed | TABLE 1 in text.md |
| f_3 | focal length | position 3 | 58.8 | mm | 0.235 | printed | TABLE 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 60.60537 | mm | 0.3528 | printed | TABLE 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The largest focal length is printed as 55.8 in the heading and as 58.8 in the table. The table is
  right.
- Surfaces 2 and 3 are a filter in front of the lens. Surface 1 is printed as (FL) and has no glass;
  it is probably the rim of the filter mount.
- The patent also prints the spaces for a near object; they are in text.md.
- The table was read by an AI from the text of the patent and traced before it was taken.
