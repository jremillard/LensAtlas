# Zoom lens, 10 elements, 39.34207 to 154.3565 mm, f/4.93 to 12.38

- lens: US6433940B1/embodiment-8
- source: US6433940B1
- example: Embodiment 8 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.34207 to 154.3565
- f_number: 4.93 to 12.38
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom optical system". It has 10 elements
and 2 aspheric surfaces. The focal length is 39.34207 to 154.3565 mm at f/4.93 to 12.38. The table
gives 3 positions.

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
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d4 | d12 | d13 | d18 |
|---|---|---|---|---|---|---|
| 1 | 39.34207 | 4.93 | 3.4232 | 0.5 | 14.49499 | 8.38971 |
| 2 | 78.02837 | 7.49 | 12.58945 | 0.5 | 7.46666 | 29.23621 |
| 3 | 154.35649 | 12.38 | 16.38676 | 0.5 | 3.29506 | 71.59514 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -44.565 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | -66.0577 | 0.15 | air |  |
| 3 | 24.1165 | 3.8 | 1.497 / 81.54 | element 2 |
| 4 | -237.8975 | d4 | air |  |
| 5 | -20.795 | 1.45 | 1.834 / 37.16 | element 3 |
| 6 | 11.1186 | 3.55 | 1.72825 / 28.46 | element 4 |
| 7 | 160.8286 | 0.12 | air |  |
| 8 | 19.6614 | 3.6336 | 1.80809 / 22.76 | element 5 |
| 9 | 15.0183 | 3 | 1.51742 / 52.43 | element 6 |
| 10 | -64.0395 | 0.15 | air |  |
| 11 | 32.3241 | 2.45 | 1.51633 / 64.14 | element 7 |
| 12 | -19.3761 | d12 | air | asphere |
| 13 | infinity | d13 | air | stop |
| 14 | -18.9165 | 0.15 | 1.52288 / 52.5 | element 8, asphere |
| 15 | -26.9708 | 2.3 | 1.80809 / 22.76 | element 9 |
| 16 | -17.9565 | 3.2228 | air |  |
| 17 | -9.7 | 1.6 | 1.72916 / 54.68 | element 10 |
| 18 | -59.2171 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -0.7229 | 4.2016E-05 | -6.4534E-10 | 5.4085E-11 | 5.8453E-11 |
| 14 | -10.9706 | -8.7105E-05 | 2.7106E-06 | -1.6444E-08 | 1.2744E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.34207 | mm | 0.157 | printed | Embodiment 8 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.38971 | mm | 0.23605242 | printed | Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 78.02837 | mm | 0.312 | printed | Embodiment 8 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 29.23621 | mm | 0.46817022 | printed | Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 154.35649 | mm | 0.617 | printed | Embodiment 8 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 71.59514 | mm | 0.92613894 | printed | Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Radii 2, 5 and 17 are printed without a minus sign (66.0577, 20.7950, 9.7000). They are taken as
  negative: only so do all three focal lengths and back focal lengths follow, within 0.01 %, and no
  other choice of up to five signs comes nearer than 20 %.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.009 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
