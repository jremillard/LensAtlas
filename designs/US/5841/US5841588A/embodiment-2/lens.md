# Zoom lens, 15 elements, 71.558 to 292 mm, f/4.04 to 5.51

- lens: US5841588A/embodiment-2
- source: US5841588A
- example: Embodiment 2 (table 2) in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 71.558 to 292
- f_number: 4.04 to 5.51
- half_field_deg: 16.8 to 4.25
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system with vibration reduction means".
It has 15 elements with spherical surfaces only. The focal length is 71.558 to 292 mm at f/4.04 to
5.51, with a half field of 16.8 to 4.25 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d9 | d13 | d23 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 71.558 | 4.04 | 16.8 | 3.08398 | 3.58173 | 50.67682 | 22.89455 | 40.201 |
| 2 | 292 | 5.51 | 4.25 | 70.01885 | 6.8652 | 3.1613 | 0.19173 | 94.3233 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 218.5208 | 2.2 | 1.80384 / 33.89 | element 1 |
| 2 | 89.1647 | 6.8 | 1.49782 / 82.52 | element 2 |
| 3 | -616.2205 | 0.4 | air |  |
| 4 | 94.7992 | 5.8 | 1.5168 / 64.1 | element 3 |
| 5 | -1595.7825 | d5 | air |  |
| 6 | -194.5494 | 1.7 | 1.79631 / 40.9 | element 4 |
| 7 | 45.8306 | 2.5 | air |  |
| 8 | 36.656 | 4.6 | 1.71736 / 29.46 | element 5 |
| 9 | 150.6743 | d9 | air |  |
| 10 | -60.693 | 1.5 | 1.79631 / 40.9 | element 6 |
| 11 | 53.7211 | 0.9 | air |  |
| 12 | 69.4728 | 4.4 | 1.71736 / 29.46 | element 7 |
| 13 | -100.0553 | d13 | air |  |
| 14 | infinity | 1.5 | air | stop |
| 15 | 64.3911 | 2 | 1.80384 / 33.89 | element 8 |
| 16 | 36.2299 | 4 | 1.60311 / 60.64 | element 9 |
| 17 | -138.374 | 0.8 | air |  |
| 18 | 982.0967 | 5.5 | 1.56384 / 60.69 | element 10 |
| 19 | -72.2576 | 1.5 | 1.744 / 45 | element 11 |
| 20 | -158.2483 | 0.8 | air |  |
| 21 | 73.7868 | 4.5 | 1.60311 / 60.64 | element 12 |
| 22 | -39.8805 | 1.5 | 1.80384 / 33.89 | element 13 |
| 23 | -140.2482 | d23 | air |  |
| 24 | 195.1388 | 3 | 1.69911 / 27.83 | element 14 |
| 25 | -74.7013 | 3.6 | air |  |
| 26 | -70.3422 | 1.5 | 1.772789 / 49.45 | element 15 |
| 27 | 32.5003 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.558 | mm | 0.286 | printed | Embodiment 2 (table 2) in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 40.201 | mm | 0.429348 | printed | Embodiment 2 (table 2) in text.md |
| f_2 | focal length | position 2 | 292 | mm | 1.17 | printed | Embodiment 2 (table 2) in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 94.3233 | mm | 1.752 | printed | Embodiment 2 (table 2) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 35.6560 for the radius of surface 8. It is 36.6560: with it the four numbers f =
  71.558 and 292.000, image distance 40.201 and the focal length of the second group (-170.00, as in
  embodiment 1) follow exactly.
- The patent prints the image distance 92.3233 for the longer focal length. The table gives 94.3233,
  so one digit of it is wrong.
- The table was read by an AI from the text of the patent and traced before it was taken.
