# Zoom lens, 7 elements, 28.5 to 58.8 mm, f/3.5 to 5.3

- lens: US5963379A/embodiment-1
- source: US5963379A
- example: TABLE 1 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 6
- object: finite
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

- The object distance from surface 1 changes: see the table.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | half field (deg) | d9 | d18 |
|---|---|---|---|---|---|---|
| 1 | 28.5 | infinity | 3.5 | 32.2 | 21.76423 | 38.40663 |
| 2 | 42 | infinity | not given | not given | 8.81781 | 48.29715 |
| 3 | 58.8 | infinity | 5.3 | 16.2 | 1.00885 | 60.60537 |
| 4 | 26.084 | 373.999 | not given | not given | 25.4948 | 38.40663 |
| 5 | 36.956 | 373.954 | not given | not given | 12.54838 | 48.29715 |
| 6 | 49.367 | 373.955 | not given | not given | 4.73942 | 60.60537 |

## Prescription

| surface | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|
| 1 | infinity | 2.6 | air | 18.62 |  |
| 2 | infinity | 2 | 1.5168 / 64.1 | 16.88 |  |
| 3 | infinity | 1 | air | 16.09 |  |
| 4 | 24.0425 | 1.5 | 1.80384 / 33.89 | 12.905 | element 1 |
| 5 | 14.4776 | 6.5 | air | 11.035 |  |
| 6 | -493.48 | 1.5 | 1.79631 / 40.9 | 10.595 | element 2 |
| 7 | 24.4045 | 1 | air | 9.95 |  |
| 8 | 21.5255 | 3.5 | 1.804581 / 25.5 | 10 | element 3 |
| 9 | 93.0678 | d9 | air | 9.815 |  |
| 10 | 34.4403 | 2.2 | 1.6968 / 55.6 | 7.4 | element 4 |
| 11 | -227.8123 | 0.1 | air | 7.34 |  |
| 12 | 14.2791 | 3.2 | 1.61272 / 58.54 | 7.16 | element 5 |
| 13 | 106.7461 | 1.2 | air | 6.765 |  |
| 14 | infinity | 1.2 | air | 6.37 | stop |
| 15 | -63.5976 | 1.2 | 1.7552 / 27.61 | 6 | element 6 |
| 16 | 13.6618 | 1.6 | air | 5.645 |  |
| 17 | 225.289 | 3.3 | 1.60342 / 38.03 | 5.68 | element 7 |
| 18 | -20.6444 | d18 | air | 5.8 | to the image |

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
| fg1 | focal length of lens group 1, surfaces 4 to 9 |  | -39.583 | mm | 0.317 | printed | TABLE 1 and TABLE 4 in text.md |
| fg2 | focal length of lens group 2, surfaces 10 to 18 |  | 29 | mm | 0.5 | printed | TABLE 1 and TABLE 4 in text.md |
| bf_4 | paraxial image distance from the last surface | position 4 | 38.40663 | mm | 0.154 | printed | TABLE 1 in text.md |
| bf_5 | paraxial image distance from the last surface | position 5 | 48.29715 | mm | 0.193 | printed | TABLE 1 in text.md |
| bf_6 | paraxial image distance from the last surface | position 6 | 60.60537 | mm | 0.242 | printed | TABLE 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The semi-diameters are half the printed effective diameters.
- Positions 4 to 6 are the printed settings for a near object. The patent prints R = 471.5, 468.4,
  472.9 without saying from where. Counted from the object to the image it gives the printed image
  distances within 0.03 mm; counted from the lens it does not. The object distances and the focal
  lengths are calculated.
- The largest focal length is printed as 55.8 in the heading and as 58.8 in the table. The table is
  right.
- Surfaces 2 and 3 are a filter in front of the lens. Surface 1 is printed as (FL) and has no glass;
  it is probably the rim of the filter mount.
- The table was read by an AI from the text of the patent and traced before it was taken.
