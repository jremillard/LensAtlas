# Zoom lens, 12 elements, 28.978 to 135.27 mm, f/4.679 to 7.184

- lens: US6433938B1/embodiment-5
- source: US6433938B1
- example: Embodiment 5 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.978 to 135.27
- f_number: 4.679 to 7.184
- half_field_deg: 38.25 to 8.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Pentax Corporation from the patent "Zoom lens system". It has 12 elements and 2
aspheric surfaces. The focal length is 28.978 to 135.27 mm at f/4.679 to 7.184, with a half field of
38.25 to 8.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d19 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 28.978 | 4.679 | 38.25 | 0.913 | 19.409 | 10.889 | 41.133 |
| 2 | 62.25 | 6.004 | 18.5 | 17.004 | 9.096 | 5.778 | 58.997 |
| 3 | 135.27 | 7.184 | 8.75 | 33.38 | 1.088 | 2.912 | 73.225 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 142.216 | 2.7 | 1.80518 / 25.42 | element 1 |
| 2 | 60.186 | 6.5 | 1.48749 / 70.23 | element 2 |
| 3 | -337.896 | 0.2 | air |  |
| 4 | 46.151 | 4.65 | 1.713 / 53.87 | element 3 |
| 5 | 138.514 | d5 | air |  |
| 6 | 101.25 | 1.6 | 1.7725 / 49.6 | element 4 |
| 7 | 14.925 | 0.08 | 1.5254 / 51.81 | element 5 |
| 8 | 15.139 | 6.136 | air | asphere |
| 9 | -26.169 | 1.6 | 1.72916 / 54.68 | element 6 |
| 10 | 42.175 | 0.2 | air |  |
| 11 | 32.65 | 2.9 | 1.80809 / 22.76 | element 7 |
| 12 | -126.198 | d12 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 39.506 | 2.8 | 1.48749 / 70.23 | element 8 |
| 15 | -65.213 | 0.2 | air |  |
| 16 | 32.094 | 2.8 | 1.48749 / 70.23 | element 9 |
| 17 | -120.62 | 3.038 | air |  |
| 18 | -34.953 | 1.54 | 1.84666 / 23.78 | element 10 |
| 19 | -234.122 | d19 | air |  |
| 20 | 27.111 | 5.2 | 1.51633 / 64.14 | element 11 |
| 21 | -33.298 | 4.677 | air |  |
| 22 | -156.822 | 1.7 | 1.75512 / 45.6 | element 12, asphere |
| 23 | 46.336 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -1.8371E-07 | 1.6169E-08 | 6.8133E-10 | -5.755E-13 |
| 22 | 0 | -3.6801E-05 | -9.3799E-08 | 4.3307E-10 | -2.3714E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.978 | mm | 0.116 | printed | Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 41.133 | mm | 0.173868 | printed | Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 62.25 | mm | 0.249 | printed | Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 58.997 | mm | 0.3735 | printed | Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 135.27 | mm | 0.541 | printed | Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 73.225 | mm | 0.81162 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Thickness 10 is printed as 0.500. It is taken as 0.200, as in the other embodiments: only so do
  all three focal lengths and back focal lengths follow, within 0.01 %. As printed they are up to 9
  % off.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0048 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
