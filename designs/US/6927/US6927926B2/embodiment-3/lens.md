# Telephoto lens with internal focusing, 12 elements, 300 mm, f/2.8

- lens: US6927926B2/embodiment-3
- source: US6927926B2
- example: Numerical Data 3 in text.md
- type: telephoto lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 249.06 to 299.9986
- f_number: 2.8
- half_field_deg: 2.33
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Olympus Corporation from the patent "Telephoto lens and telephoto lens apparatus
having the same". It has 12 elements with spherical surfaces only. The focal length is 249.06 to
299.9986 mm at f/2.8, with a half field of 2.33 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the calculated image of
  the object.

| position | focal length | object distance | F-number | half field (deg) | d8 | d13 | d17 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 299.9986 | infinity | 2.8 | 2.33 | 52.2724 | 36.8207 | 5.22 | 96.49354 |
| 2 | 249.06 | 1685.0494 | not given | not given | 69.4098 | 3.1843 | 21.721 | 96.49236 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 248.8583 | 6.2258 | 1.7495 / 35.28 | element 1 |
| 2 | 149.7739 | 2.182 | air |  |
| 3 | 133.6304 | 18.5 | 1.497 / 81.54 | element 2 |
| 4 | -317.0995 | 0.5859 | air |  |
| 5 | 130.9539 | 14.496 | 1.497 / 81.54 | element 3 |
| 6 | 938.4581 | 7.4719 | air |  |
| 7 | -399.8887 | 6 | 1.834 / 37.16 | element 4 |
| 8 | -5911.8564 | d8 | air |  |
| 9 | -1176.4309 | 9.5252 | 1.84666 / 23.78 | element 5 |
| 10 | -139.4432 | 3.588 | 1.6393 / 44.87 | element 6 |
| 11 | -8552.4362 | 1.2541 | air |  |
| 12 | -1073.3817 | 3.4426 | 1.6968 / 55.53 | element 7 |
| 13 | 93.0994 | d13 | air |  |
| 14 | 86.4715 | 3.5687 | 1.801 / 34.97 | element 8 |
| 15 | 57.056 | 1.6186 | air |  |
| 16 | 58.0496 | 12.1657 | 1.497 / 81.54 | element 9 |
| 17 | -190.395 | d17 | air |  |
| 18 | infinity | 12 | air | stop |
| 19 | -719.5271 | 4.568 | 1.56732 / 42.82 | element 10 |
| 20 | 52.1479 | 10.0933 | 1.8061 / 40.92 | element 11 |
| 21 | 529.2439 | 0.5526 | air |  |
| 22 | 68.1373 | 6.3521 | 1.6968 / 55.53 | element 12 |
| 23 | 42.0858 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 299.9986 | mm | 1.2 | printed | Numerical Data 3 in text.md |
| magnification_2 | magnification | position 2 | -0.1943 |  | 0.002 | printed | Numerical Data 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Position 2 is the near setting. The printed distance is that from the object to surface 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
