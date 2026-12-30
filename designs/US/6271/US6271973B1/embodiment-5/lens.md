# Zoom lens, 8 elements, 39.8988 to 151.9911 mm, f/5.1 to 12.48

- lens: US6271973B1/embodiment-5
- source: US6271973B1
- example: Embodiment 5 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 39.8988 to 151.9911
- f_number: 5.1 to 12.48
- half_field_deg: 27.475 to 7.905
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length lens system". It has 8
elements and 3 aspheric surfaces. The focal length is 39.8988 to 151.9911 mm at f/5.1 to 12.48, with
a half field of 27.475 to 7.905 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d10 | d14 |
|---|---|---|---|---|---|---|
| 1 | 39.8988 | 5.1 | 27.475 | 1.3 | 18.5443 | 11.2822 |
| 2 | 61.7361 | 7.32 | 18.695 | 5.6532 | 11.5778 | 28.1502 |
| 3 | 99.6372 | 10.13 | 11.925 | 13.6738 | 5.6813 | 52.2898 |
| 4 | 151.9911 | 12.48 | 7.905 | 22.9168 | 0.8 | 78.1944 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.1015 | 2.78 | 1.497 / 81.61 | element 1 |
| 2 | -39.8806 | 0.8 | 1.72825 / 28.31 | element 2 |
| 3 | -80.4363 | d3 | air |  |
| 4 | -16.1258 | 0.8 | 1.835 / 42.97 | element 3 |
| 5 | 6.4644 | 3.2 | 1.8061 / 33.27 | element 4 |
| 6 | -90.0913 | 1.09 | air |  |
| 7 | infinity | 1.88 | air | stop |
| 8 | 44.8638 | 3.4 | 1.58313 / 59.44 | element 5, asphere |
| 9 | -7.1402 | 0.8 | 1.72825 / 28.31 | element 6 |
| 10 | -11.7586 | d10 | air |  |
| 11 | -395.9679 | 3.1 | 1.68893 / 31.16 | element 7, asphere |
| 12 | -31.9053 | 4.24 | air | asphere |
| 13 | -12.7446 | 1 | 1.755 / 52.32 | element 8 |
| 14 | 194.9241 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 3.8209 | -5.242E-05 | 6.4023E-07 | -7.4883E-09 | 3.7296E-10 |
| 11 | 0 | 2.5788E-05 | -6.4022E-07 | 1.1646E-08 | -1.0021E-10 |
| 12 | 0 | -1.407E-05 | -6.4022E-07 | 1.0731E-08 | -9.9156E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.8988 | mm | 0.16 | printed | Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 11.2822 | mm | 0.2393928 | printed | Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 61.7361 | mm | 0.247 | printed | Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 28.1502 | mm | 0.3704166 | printed | Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 99.6372 | mm | 0.399 | printed | Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 52.2898 | mm | 0.5978232 | printed | Embodiment 5 in text.md |
| f_4 | focal length | position 4 | 151.9911 | mm | 0.608 | printed | Embodiment 5 in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 78.1944 | mm | 0.9119466 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
