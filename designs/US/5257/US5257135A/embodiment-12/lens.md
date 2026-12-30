# Zoom lens, 6 elements, 36 to 78 mm, f/4.1 to 5.8

- lens: US5257135A/embodiment-12
- source: US5257135A
- example: Embodiment 12 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 78
- f_number: 4.1 to 5.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 6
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

| position | focal length | F-number | d4 | d8 | d9 | d13 |
|---|---|---|---|---|---|---|
| 1 | 36 | 4.1 | 4 | 4.443 | 7 | 43.01368 |
| 2 | 50 | 4.9 | 19.873 | 4.385 | 4 | 46.07036 |
| 3 | 78 | 5.8 | 36.7 | 3 | 1 | 50.45297 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.484 | 1.7 | 1.84666 / 23.83 | element 1 |
| 2 | 31.457 | 3 | air | asphere |
| 3 | 34.612 | 9 | 1.671 / 51.73 | element 2, asphere |
| 4 | 142.34 | d4 | air | asphere |
| 5 | -1099.892 | 2.5 | 1.7725 / 49.77 | element 3, asphere |
| 6 | 11.077 | 3.939 | air |  |
| 7 | 17.438 | 3 | 1.78472 / 25.75 | element 4, asphere |
| 8 | 27.707 | d8 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | 13.622 | 8 | 1.5168 / 64.2 | element 5, asphere |
| 11 | -21.377 | 1 | air | asphere |
| 12 | 38.698 | 2.868 | 1.84666 / 23.83 | element 6, asphere |
| 13 | 17.961 | d13 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | 1.5802E-06 | 0 | 0 | 0 | 0 |
| 3 | 0 | 1.6485E-06 | 0 | 0 | 0 | 0 |
| 4 | 0 | -6.4444E-07 | 0 | 0 | 0 | 0 |
| 5 | 0 | -2.6967E-07 | 0 | 0 | 0 | 0 |
| 7 | 0 | 1.0238E-05 | 6.9817E-08 | -4.3795E-11 | -5.9622E-13 | 8.8122E-16 |
| 8 | 0 | -1.3214E-05 | -5.0811E-08 | -7.5223E-11 | -1.0203E-12 | -1.9776E-14 |
| 10 | 0 | -3.1185E-05 | -1.1489E-07 | -9.4553E-10 | -1.2912E-11 | -1.0962E-13 |
| 11 | 0 | 3.2059E-05 | 5.9924E-08 | -1.5392E-09 | -3.0909E-11 | -2.7685E-13 |
| 12 | 0 | -4.5835E-05 | -2.0291E-07 | -5.2258E-09 | -1.503E-11 | 7.2496E-14 |
| 13 | 0 | 1.7395E-06 | 2.1583E-08 | 5.3292E-10 | 3.221E-12 | 1.3377E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Embodiment 12 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 12 in text.md |
| f_3 | focal length | position 3 | 78 | mm | 0.312 | printed | Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0083 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
