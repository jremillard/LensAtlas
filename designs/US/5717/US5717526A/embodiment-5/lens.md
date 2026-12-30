# Zoom lens, 12 elements, 38.6216 to 121.2835 mm, f/4.3 to 9

- lens: US5717526A/embodiment-5
- source: US5717526A
- example: Embodiment 5, table 5 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.6216 to 121.2835
- f_number: 4.3 to 9
- half_field_deg: 29.155 to 9.76
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 12
elements and 1 aspheric surface. The focal length is 38.6216 to 121.2835 mm at f/4.3 to 9, with a
half field of 29.155 to 9.76 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d6 | d9 | d11 | d15 | d21 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 38.6216 | 4.3 | 29.155 | 1.875 | 2.008 | 4.984 | 2.633 | 15.8165 | 9.3936 |
| 2 | 74.6418 | 6.7 | 15.48 | 11.4665 | 3.0822 | 2.8356 | 3.7072 | 9.2173 | 27.4144 |
| 3 | 121.2835 | 9 | 9.76 | 18.263 | 3.875 | 1.25 | 4.5 | 5.2833 | 46.5512 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.8881 | 4.5 | 1.5186 / 69.98 | element 1 |
| 2 | -42.1559 | 1.25 | 1.86074 / 23.01 | element 2 |
| 3 | -74.9785 | d3 | air |  |
| 4 | -43.4086 | 1 | 1.835 / 42.97 | element 3 |
| 5 | 38.7159 | 3.125 | 1.7552 / 27.53 | element 4 |
| 6 | -50.5735 | d6 | air | asphere |
| 7 | -17.6648 | 1 | 1.835 / 42.97 | element 5 |
| 8 | 33.1885 | 2.25 | 1.78472 / 25.7 | element 6 |
| 9 | -97.6276 | d9 | air |  |
| 10 | 58.4907 | 2.125 | 1.5168 / 64.1 | element 7 |
| 11 | -25.0518 | d11 | air |  |
| 12 | infinity | 2.25 | air | stop |
| 13 | 32.8252 | 3.75 | 1.5186 / 69.98 | element 8 |
| 14 | -12.1264 | 1.125 | 1.80458 / 25.5 | element 9 |
| 15 | -23.6794 | d15 | air |  |
| 16 | -348.2167 | 3.375 | 1.86074 / 23.01 | element 10 |
| 17 | -25.688 | 0.606 | air |  |
| 18 | -58.3512 | 1.25 | 1.8061 / 40.73 | element 11 |
| 19 | 97.0929 | 4.952 | air |  |
| 20 | -13.7701 | 1.375 | 1.835 / 42.97 | element 12 |
| 21 | -115.8357 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -1.0735E-05 | -1.4067E-07 | 1.715E-09 | -1.1957E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.6216 | mm | 0.154 | printed | Embodiment 5, table 5 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 9.3936 | mm | 0.2317296 | printed | Embodiment 5, table 5 in text.md |
| f_2 | focal length | position 2 | 74.6418 | mm | 0.299 | printed | Embodiment 5, table 5 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 27.4144 | mm | 0.4478508 | printed | Embodiment 5, table 5 in text.md |
| f_3 | focal length | position 3 | 121.2835 | mm | 0.485 | printed | Embodiment 5, table 5 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 46.5512 | mm | 0.727701 | printed | Embodiment 5, table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0089 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
