# Zoom lens, 8 elements, 28.8 to 82.5 mm, f/4.1 to 5.8

- lens: US5257135A/embodiment-10
- source: US5257135A
- example: Embodiment 10 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 82.5
- f_number: 4.1 to 5.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 8
elements and 8 aspheric surfaces. The focal length is 28.8 to 82.5 mm at f/4.1 to 5.8. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent writes the conic as 1 - ε c² r²; here K = ε - 1.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d11 | d12 | d16 |
|---|---|---|---|---|---|---|
| 1 | 28.8 | 4.1 | 2 | 6.646 | 7 | 40.62118 |
| 2 | 50 | 4.9 | 19.033 | 3.972 | 4 | 49.79727 |
| 3 | 82.5 | 5.8 | 34.671 | 3 | 1 | 57.27036 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.303 | 1.7 | 1.84666 / 23.82 | element 1 |
| 2 | 51 | 10 | 1.67 / 57.07 | element 2 |
| 3 | 433.124 | 0.1 | air |  |
| 4 | 34.647 | 4 | 1.7725 / 49.77 | element 3 |
| 5 | 37.036 | d5 | air |  |
| 6 | 23.933 | 2.5 | 1.7725 / 49.77 | element 4, asphere |
| 7 | 10.249 | 7 | air |  |
| 8 | -764.965 | 2 | 1.7725 / 49.77 | element 5, asphere |
| 9 | 17.142 | 1.571 | air | asphere |
| 10 | 27.933 | 2 | 1.80518 / 25.43 | element 6, asphere |
| 11 | 261.492 | d11 | air | asphere |
| 12 | infinity | d12 | air | stop |
| 13 | 13.67 | 8 | 1.4931 / 83.58 | element 7, asphere |
| 14 | -19.825 | 1 | air | asphere |
| 15 | 34.896 | 2.868 | 1.84666 / 23.83 | element 8, asphere |
| 16 | 18.585 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -2.1123E-05 | 0 | 0 | 0 | 0 |
| 8 | 0 | -7.498E-06 | -4.6684E-07 | -9.9534E-10 | 1.2148E-11 | 1.398E-13 |
| 9 | 0 | 1.3222E-06 | 7.5786E-09 | 4.5692E-11 | 1.9353E-13 | 7.8471E-16 |
| 10 | 0 | 3.2493E-05 | 9.49E-08 | 6.7364E-10 | 5.8229E-13 | -4.2438E-14 |
| 11 | 0 | -2.8703E-05 | -2.0502E-07 | -1.7964E-09 | -4.1216E-12 | 3.6848E-14 |
| 13 | 0 | -3.2731E-05 | -1.9731E-07 | -9.5636E-10 | -9.98E-12 | -7.1499E-14 |
| 14 | 0 | 3.234E-05 | 6.6706E-08 | -1.7053E-09 | -3.4175E-11 | -2.9365E-13 |
| 15 | 0 | -4.6422E-05 | -1.9787E-07 | -4.9944E-09 | -1.3816E-11 | 7.5508E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | Embodiment 10 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 10 in text.md |
| f_3 | focal length | position 3 | 82.5 | mm | 0.33 | printed | Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.026 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
