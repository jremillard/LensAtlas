# Zoom lens, 14 elements, 5.97 to 56.4 mm, f/0.9 to 1.2

- lens: US5815323A/embodiment-2
- source: US5815323A
- example: Second Embodiment in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.97 to 56.4
- f_number: 0.9 to 1.2
- half_field_deg: 27.9 to 2.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Fast aspherical zoom lens
system". It has 14 elements and 1 aspheric surface. The focal length is 5.97 to 56.4 mm at f/0.9 to
1.2, with a half field of 27.9 to 2.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 5.97 | 0.9 | 27.9 | 0.9 | 34.37 | 3.09 | 0 |
| 2 | 17.97 | 0.9 | 9.2 | 22.12 | 8.96 | 7.28 | 0 |
| 3 | 56.4 | 1.2 | 2.9 | 33.67 | 2.91 | 1.78 | 0 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 119.686 | 2 | 1.80518 / 25.4 | element 1 |
| 2 | 47.086 | 11 | 1.60311 / 60.7 | element 2 |
| 3 | -261.938 | 0.1 | air |  |
| 4 | 44.168 | 5.83 | 1.7725 / 49.6 | element 3 |
| 5 | 151.587 | d5 | air |  |
| 6 | 61.389 | 1.5 | 1.804 / 46.6 | element 4 |
| 7 | 14.495 | 5.08 | air |  |
| 8 | -20.09 | 1.5 | 1.7725 / 49.6 | element 5 |
| 9 | 17.012 | 3.7 | 1.84666 / 23.8 | element 6 |
| 10 | -521.517 | d10 | air |  |
| 11 | -24.077 | 1.5 | 1.72916 / 54.7 | element 7 |
| 12 | -143.563 | d12 | air |  |
| 13 | infinity | 0.5 | 1.51633 / 64.1 | cover plate |
| 14 | infinity | 1 | air |  |
| 15 | infinity | 2.8 | air | stop |
| 16 | 162.914 | 5.8 | 1.6968 / 55.5 | element 8 |
| 17 | -25.889 | 0.1 | air |  |
| 18 | 33.448 | 4.3 | 1.48749 / 70.2 | element 9 |
| 19 | 13093.563 | 3.36 | air |  |
| 20 | -23.722 | 1.7 | 1.84666 / 23.8 | element 10 |
| 21 | -56.63 | 7.59 | air |  |
| 22 | 27.856 | 5.76 | 1.58913 / 61.2 | element 11 |
| 23 | -125.505 | 0.1 | air |  |
| 24 | 17.183 | 4.6 | 1.48749 / 70.2 | element 12 |
| 25 | 30.732 | 4.08 | air |  |
| 26 | 18.621 | 1.4 | 1.84666 / 23.8 | element 13, asphere |
| 27 | 10.088 | 1.46 | air |  |
| 28 | 17.558 | 5.7 | 1.6968 / 55.5 | element 14 |
| 29 | -73.408 | 5.73 | air |  |
| 30 | infinity | 5.7 | 1.49782 / 66.8 | cover plate |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 26 | 0 | -2.5802E-05 | -2.2055E-08 | -4.0327E-10 | -1.885E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.97 | mm | 0.0239 | printed | Second Embodiment in text.md |
| f_2 | focal length | position 2 | 17.97 | mm | 0.0719 | printed | Second Embodiment in text.md |
| f_3 | focal length | position 3 | 56.4 | mm | 0.226 | printed | Second Embodiment in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0 | mm | 0.05 | printed | Second Embodiment in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0 | mm | 0.05 | printed | Second Embodiment in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 0 | mm | 0.05 | printed | Second Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop has a row of its own here. Surfaces after row 15 have a number one higher than in the
  patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
