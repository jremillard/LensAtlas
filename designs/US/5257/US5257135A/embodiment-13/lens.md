# Zoom lens, 9 elements, 28.8 to 82.5 mm, f/4.1 to 5.8

- lens: US5257135A/embodiment-13
- source: US5257135A
- example: Embodiment 13 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 82.5
- f_number: 4.1 to 5.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 9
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

| position | focal length | F-number | d5 | d11 | d16 | d18 |
|---|---|---|---|---|---|---|
| 1 | 28.8 | 4.1 | 0.89 | 13.265 | 3.415 | 35.06046 |
| 2 | 50 | 4.9 | 18.824 | 7.154 | 10.526 | 35.06155 |
| 3 | 82.5 | 5.8 | 35.656 | 3 | 15.68 | 35.06158 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.684 | 1.7 | 1.84666 / 23.82 | element 1 |
| 2 | 51 | 7.7 | 1.67 / 57.07 | element 2 |
| 3 | 382.387 | 0.1 | air |  |
| 4 | 35.423 | 4 | 1.7725 / 49.77 | element 3 |
| 5 | 37.901 | d5 | air |  |
| 6 | 24.778 | 2.5 | 1.7725 / 49.77 | element 4, asphere |
| 7 | 10.421 | 7 | air |  |
| 8 | 220.607 | 2 | 1.7725 / 49.77 | element 5, asphere |
| 9 | 21.768 | 1.5 | air |  |
| 10 | 38.52 | 2 | 1.80518 / 25.43 | element 6, asphere |
| 11 | 128.741 | d11 | air | asphere |
| 12 | infinity | 1 | air | stop |
| 13 | 13.488 | 8 | 1.4931 / 83.58 | element 7, asphere |
| 14 | -20.998 | 1 | air | asphere |
| 15 | 26.171 | 2.868 | 1.84666 / 23.83 | element 8, asphere |
| 16 | 16.775 | d16 | air |  |
| 17 | 16369.289 | 2 | 1.7725 / 49.77 | element 9, asphere |
| 18 | 153.047 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -2.4754E-05 | 0 | 0 | 0 | 0 |
| 8 | 0 | -5.7448E-06 | -4.7067E-07 | -1.1961E-09 | 1.0254E-11 | 1.2715E-13 |
| 10 | 0 | 3.3877E-05 | 1.1068E-07 | 8.2852E-10 | 1.4787E-12 | -3.8213E-14 |
| 11 | 0 | -2.5593E-05 | -2.2357E-07 | -2.0054E-09 | -5.3249E-12 | 3.1232E-14 |
| 13 | 0 | -3.2277E-05 | -1.8024E-07 | -9.5816E-10 | -1.0725E-11 | -7.8771E-14 |
| 14 | 0 | 3.2602E-05 | 6.5356E-08 | -1.684E-09 | -3.3672E-11 | -2.8847E-13 |
| 15 | 0 | -4.5092E-05 | -2.0606E-07 | -5.0083E-09 | -1.3599E-11 | 7.7067E-14 |
| 17 | 0 | -2.5638E-07 | 2.0962E-09 | 9.6998E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | Embodiment 13 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 13 in text.md |
| f_3 | focal length | position 3 | 82.5 | mm | 0.33 | printed | Embodiment 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.015 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
