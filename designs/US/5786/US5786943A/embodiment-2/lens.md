# Zoom lens, 14 elements, 6.18 to 87.49 mm, f/1.2 to 1.8

- lens: US5786943A/embodiment-2
- source: US5786943A
- example: Second Embodiment in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.18 to 87.49
- f_number: 1.2 to 1.8
- half_field_deg: 26.7 to 1.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system having a high
zoom ratio". It has 14 elements with spherical surfaces only. The focal length is 6.18 to 87.49 mm
at f/1.2 to 1.8, with a half field of 26.7 to 1.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 6.18 | 1.2 | 26.7 | 0.96 | 40.01 | 4.77 | 0 |
| 2 | 30 | 1.2 | 5.5 | 30.4 | 4.99 | 10.34 | 0 |
| 3 | 87.49 | 1.8 | 1.9 | 39.03 | 5.93 | 0.77 | 0 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 111.4 | 2 | 1.80518 / 25.4 | element 1 |
| 2 | 47 | 11.4 | 1.62041 / 60.3 | element 2 |
| 3 | -301.001 | 0.1 | air |  |
| 4 | 45.1 | 5.5 | 1.6968 / 55.5 | element 3 |
| 5 | 151.47 | d5 | air |  |
| 6 | 77.48 | 1.3 | 1.804 / 46.6 | element 4 |
| 7 | 13.31 | 5.76 | air |  |
| 8 | -17.929 | 1.4 | 1.6968 / 55.5 | element 5 |
| 9 | 17.929 | 3.2 | 1.84666 / 23.8 | element 6 |
| 10 | -202.5 | d10 | air |  |
| 11 | -27.3 | 1.4 | 1.6968 / 55.5 | element 7 |
| 12 | -258.52 | d12 | air |  |
| 13 | infinity | 0.5 | 1.51633 / 64.1 | cover plate |
| 14 | infinity | 1 | air |  |
| 15 | infinity | 2.8 | air | stop |
| 16 | 64.7 | 5.9 | 1.72916 / 54.7 | element 8 |
| 17 | -27.06 | 0.14 | air |  |
| 18 | 39.866 | 3.8 | 1.58913 / 61.2 | element 9 |
| 19 | -70.16 | 2.2 | air |  |
| 20 | -23 | 1.3 | 1.84666 / 23.8 | element 10 |
| 21 | -138.296 | 0.1 | air |  |
| 22 | 22.8 | 3.9 | 1.58913 / 61.2 | element 11 |
| 23 | 121.492 | 10.44 | air |  |
| 24 | infinity | 2.5 | 1.51633 / 64.1 | element 12 |
| 25 | -30.398 | 0.1 | air |  |
| 26 | 19.175 | 1.2 | 1.834 / 37.2 | element 13 |
| 27 | 8.6 | 1 | air |  |
| 28 | 13.12 | 3.2 | 1.56384 / 60.7 | element 14 |
| 29 | -59.633 | 8.6 | air |  |
| 30 | infinity | 3.5 | 1.49782 / 66.8 | cover plate |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.18 | mm | 0.0247 | printed | Second Embodiment in text.md |
| f_2 | focal length | position 2 | 30 | mm | 0.12 | printed | Second Embodiment in text.md |
| f_3 | focal length | position 3 | 87.49 | mm | 0.35 | printed | Second Embodiment in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0 | mm | 0.05 | printed | Second Embodiment in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0 | mm | 0.05 | printed | Second Embodiment in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 0 | mm | 0.05 | printed | Second Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop has a row of its own here. Surfaces after row 15 have a number one higher than in the
  patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
