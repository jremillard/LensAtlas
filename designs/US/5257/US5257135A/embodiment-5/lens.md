# Zoom lens, 7 elements, 36 to 78 mm, f/4.1 to 5.8

- lens: US5257135A/embodiment-5
- source: US5257135A
- example: Embodiment 5 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 78
- f_number: 4.1 to 5.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 7
elements and 10 aspheric surfaces. The focal length is 36 to 78 mm at f/4.1 to 5.8. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent writes the conic as 1 - ε c² r²; here K = ε - 1.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d8 | d9 | d15 |
|---|---|---|---|---|---|---|
| 1 | 36 | 4.1 | 2 | 5.453 | 7 | 45.17355 |
| 2 | 50 | 4.9 | 11.568 | 4.308 | 4 | 51.81743 |
| 3 | 78 | 5.8 | 28.334 | 3 | 1 | 58.62453 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.996 | 1.7 | 1.84666 / 23.83 | element 1 |
| 2 | 26.111 | 3 | air | asphere |
| 3 | 31.621 | 8 | 1.671 / 51.73 | element 2, asphere |
| 4 | 101.413 | d4 | air | asphere |
| 5 | -219.89 | 2.5 | 1.7725 / 49.77 | element 3, asphere |
| 6 | 11.489 | 3.914 | air |  |
| 7 | 19.208 | 3 | 1.78472 / 25.75 | element 4, asphere |
| 8 | 34.08 | d8 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | 17.484 | 3.5 | 1.5168 / 64.2 | element 5, asphere |
| 11 | -337.908 | 1 | air | asphere |
| 12 | 105.888 | 3.5 | 1.5168 / 64.2 | element 6, asphere |
| 13 | -20.285 | 1 | air |  |
| 14 | 27.001 | 2.868 | 1.84666 / 23.83 | element 7, asphere |
| 15 | 14.169 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | 1.5971E-06 | 0 | 0 | 0 | 0 |
| 3 | 0 | 1.4024E-06 | 0 | 0 | 0 | 0 |
| 4 | 0 | -2.1367E-06 | 0 | 0 | 0 | 0 |
| 5 | 0 | 2.7943E-06 | 0 | 0 | 0 | 0 |
| 7 | 0 | 7.8582E-06 | 7.6711E-08 | -5.1895E-11 | -8.4987E-13 | -9.3335E-16 |
| 8 | 0 | -1.3219E-05 | -5.0028E-08 | -3.2688E-11 | -7.4483E-13 | -1.8717E-14 |
| 10 | 0 | -3.3231E-05 | -1.7431E-07 | -9.4308E-10 | 1.4556E-12 | 1.2436E-14 |
| 11 | 0 | 3.6552E-05 | 7.7927E-08 | -1.6128E-09 | -9.5807E-13 | -9.0646E-15 |
| 12 | 0 | -2.9043E-06 | -3.1139E-09 | -3.6333E-11 | -4.5526E-13 | 1.1594E-16 |
| 14 | 0 | -8.774E-06 | -6.4534E-09 | -4.8452E-10 | -2.8426E-12 | -1.5759E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 78 | mm | 0.312 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.018 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
