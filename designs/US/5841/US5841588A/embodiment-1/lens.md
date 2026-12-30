# Zoom lens, 15 elements, 71.558 to 285 mm, f/4.03 to 5.37

- lens: US5841588A/embodiment-1
- source: US5841588A
- example: Embodiment 1 (table 1) in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 71.558 to 285
- f_number: 4.03 to 5.37
- half_field_deg: 16.8 to 4.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system with vibration reduction means".
It has 15 elements with spherical surfaces only. The focal length is 71.558 to 285 mm at f/4.03 to
5.37, with a half field of 16.8 to 4.3 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d9 | d13 | d24 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 71.558 | 4.03 | 16.8 | 3.31848 | 3.14532 | 50.38037 | 22.26586 | 40.309 |
| 2 | 285 | 5.37 | 4.3 | 68.43003 | 7.71942 | 2.41525 | 0.54533 | 92.243 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 216.6359 | 2.2 | 1.80384 / 33.89 | element 1 |
| 2 | 90.2075 | 6.8 | 1.49782 / 82.52 | element 2 |
| 3 | -566.1523 | 0.4 | air |  |
| 4 | 95.2785 | 5.8 | 1.5168 / 64.1 | element 3 |
| 5 | -2489.0437 | d5 | air |  |
| 6 | -179.9006 | 1.7 | 1.79631 / 40.9 | element 4 |
| 7 | 45.5568 | 2.5 | air |  |
| 8 | 36.4997 | 4.6 | 1.71736 / 29.46 | element 5 |
| 9 | 161.4648 | d9 | air |  |
| 10 | -61.5064 | 1.5 | 1.79631 / 40.9 | element 6 |
| 11 | 53.1262 | 0.9 | air |  |
| 12 | 68.6631 | 4.4 | 1.71736 / 29.46 | element 7 |
| 13 | -101.7493 | d13 | air |  |
| 14 | infinity | 1.5 | air | stop |
| 15 | 64.1363 | 2 | 1.80384 / 33.89 | element 8 |
| 16 | 32.0804 | 4 | 1.6172 / 54.01 | element 9 |
| 17 | -2109.5909 | 0.8 | air |  |
| 18 | 122.3555 | 5.5 | 1.64 / 60.03 | element 10 |
| 19 | -49.3323 | 1 | air |  |
| 20 | -48.7159 | 1.5 | 1.86994 / 39.82 | element 11 |
| 21 | -141.6553 | 0.8 | air |  |
| 22 | 93.7199 | 4.5 | 1.622801 / 57.03 | element 12 |
| 23 | -38.9518 | 1.5 | 1.80384 / 33.89 | element 13 |
| 24 | -107.3677 | d24 | air |  |
| 25 | 187.3634 | 3 | 1.69911 / 27.83 | element 14 |
| 26 | -71.4122 | 3.6 | air |  |
| 27 | -65.2769 | 1.5 | 1.772789 / 49.45 | element 15 |
| 28 | 32.7254 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.558 | mm | 0.286 | printed | Embodiment 1 (table 1) in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 40.309 | mm | 0.429348 | printed | Embodiment 1 (table 1) in text.md |
| f_2 | focal length | position 2 | 285 | mm | 1.14 | printed | Embodiment 1 (table 1) in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 92.243 | mm | 1.71 | printed | Embodiment 1 (table 1) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The head line of the table prints 76.558 for the shorter focal length. The table and f_W give
  71.558.
- The table was read by an AI from the text of the patent and traced before it was taken.
