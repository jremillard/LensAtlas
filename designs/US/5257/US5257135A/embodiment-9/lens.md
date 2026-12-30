# Zoom lens, 8 elements, 36 to 78 mm, f/4.1 to 5.8

- lens: US5257135A/embodiment-9
- source: US5257135A
- example: Embodiment 9 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 78
- f_number: 4.1 to 5.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 8
elements and 8 aspheric surfaces. The focal length is 36 to 78 mm at f/4.1 to 5.8. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent writes the conic as 1 - ε c² r²; here K = ε - 1.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d9 | d10 | d16 |
|---|---|---|---|---|---|---|
| 1 | 36 | 4.1 | 3 | 5.59 | 7 | 44.72198 |
| 2 | 50 | 4.9 | 9.764 | 4.151 | 4 | 52.65773 |
| 3 | 78 | 5.8 | 25.784 | 3 | 1 | 60.30504 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 96.615 | 1.7 | 1.84666 / 23.82 | element 1 |
| 2 | 51 | 7 | 1.671 / 51.73 | element 2 |
| 3 | -967.305 | 0.1 | air |  |
| 4 | 29.237 | 4 | 1.7725 / 49.77 | element 3 |
| 5 | 30.653 | d5 | air |  |
| 6 | -124.534 | 2.5 | 1.7725 / 49.77 | element 4, asphere |
| 7 | 11.234 | 3.919 | air |  |
| 8 | 19.45 | 3 | 1.78472 / 25.75 | element 5, asphere |
| 9 | 37.962 | d9 | air | asphere |
| 10 | infinity | d10 | air | stop |
| 11 | 14.768 | 3.5 | 1.5168 / 64.2 | element 6, asphere |
| 12 | -56.111 | 1 | air | asphere |
| 13 | -49.257 | 3.5 | 1.5168 / 64.2 | element 7, asphere |
| 14 | -19.546 | 1 | air | asphere |
| 15 | 40.339 | 2.868 | 1.84666 / 23.83 | element 8, asphere |
| 16 | 18.679 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 6.144E-06 | 0 | 0 | 0 | 0 |
| 8 | 0 | 7.8125E-06 | 8.7052E-08 | -5.2325E-11 | -6.8731E-13 | 7.3651E-16 |
| 9 | 0 | -1.2638E-05 | -5.5086E-08 | -4.242E-11 | -8.2369E-13 | -1.8985E-14 |
| 11 | 0 | -2.1071E-05 | -1.2531E-07 | -1.1741E-09 | -2.6426E-12 | -2.3986E-14 |
| 12 | 0 | 3.3198E-05 | 5.732E-08 | -1.4246E-09 | 2.1759E-12 | 1.8895E-14 |
| 13 | 0 | 1.6847E-06 | 4.7239E-08 | 1.4594E-10 | -7.0998E-13 | -8.4718E-15 |
| 14 | 0 | 1.1271E-06 | -2.8136E-08 | -2.3782E-10 | -5.0993E-14 | 2.2578E-15 |
| 15 | 0 | -4.4157E-05 | -1.8505E-07 | -4.756E-09 | 5.6939E-13 | 1.837E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 9 in text.md |
| f_3 | focal length | position 3 | 78 | mm | 0.312 | printed | Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.037 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
