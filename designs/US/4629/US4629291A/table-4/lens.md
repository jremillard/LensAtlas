# Zoom lens, 15 elements, 41 to 195 mm, f/2.95 to 4.1

- lens: US4629291A/table-4
- source: US4629291A
- example: TABLE IV in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 41 to 195
- f_number: 2.95 to 4.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Vivitar Corporation from the patent "Zoom lens". It has 15 elements with spherical
surfaces only. The focal length is 41 to 195 mm at f/2.95 to 4.1. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d5 | d12 | d18 | d27 |
|---|---|---|---|---|---|---|
| 1 | 41 | 2.95 | 1 | 47.969 | 14.245 | 38.502 |
| 2 | 85 | 3.5 | 17.567 | 26.956 | 4.978 | 52.209 |
| 3 | 135 | 3.7 | 26.928 | 13.815 | 2.626 | 58.348 |
| 4 | 195 | 4.1 | 31.136 | 2 | 0.5 | 68.079 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87.088 | 6.073 | 1.487 / 70.4 | element 1 |
| 2 | -357.22 | 0.2 | air |  |
| 3 | 81.894 | 6.904 | 1.517 / 69.7 | element 2 |
| 4 | -113.558 | 2 | 1.805 / 25.5 | element 3 |
| 5 | -741.212 | d5 | air |  |
| 6 | -145.203 | 2 | 1.85 / 32.2 | element 4 |
| 7 | 29.227 | 5.027 | air |  |
| 8 | -40.72 | 3.218 | 1.617 / 36.6 | element 5 |
| 9 | -28.743 | 0.329 | air |  |
| 10 | -34.696 | 2 | 1.62 / 60.3 | element 6 |
| 11 | 30.644 | 4.602 | 1.847 / 23.8 | element 7 |
| 12 | -836.811 | d12 | air |  |
| 13 | infinity | 0 | air | stop |
| 14 | 244.236 | 3.347 | 1.847 / 23.8 | element 8 |
| 15 | -159.72 | 0.2 | air |  |
| 16 | 37.449 | 7.464 | 1.487 / 70.4 | element 9 |
| 17 | -59.792 | 1.5 | 1.847 / 23.8 | element 10 |
| 18 | 128.574 | d18 | air |  |
| 19 | 34.377 | 7.312 | 1.694 / 53.3 | element 11 |
| 20 | 125.375 | 12.722 | air |  |
| 21 | 40.777 | 1.5 | 1.834 / 37.3 | element 12 |
| 22 | 17.194 | 8.377 | 1.529 / 51.6 | element 13 |
| 23 | -45.367 | 4.5 | air |  |
| 24 | -23.943 | 1.5 | 1.85 / 32.2 | element 14 |
| 25 | 50.26 | 0.724 | air |  |
| 26 | 56.06 | 3.971 | 1.847 / 23.8 | element 15 |
| 27 | -75.126 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 41 | mm | 0.164 | printed | TABLE IV in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 38.502 | mm | 0.8 | printed | TABLE IV in text.md |
| f_2 | focal length | position 2 | 85 | mm | 0.34 | printed | TABLE IV in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 52.209 | mm | 0.8 | printed | TABLE IV in text.md |
| f_3 | focal length | position 3 | 135 | mm | 0.54 | printed | TABLE IV in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 58.348 | mm | 0.8 | printed | TABLE IV in text.md |
| f_4 | focal length | position 4 | 195 | mm | 0.78 | printed | TABLE IV in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 68.079 | mm | 0.8 | printed | TABLE IV in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indexes are printed with three decimals only; the calculated focal lengths and image distances
  agree with the printed ones within 0.6 percent.
- The stop is printed as just in front of surface S13 of the patent; it is a row of its own here, so
  the later surfaces count one higher.
- The table was read by an AI from the text of the patent and traced before it was taken.
