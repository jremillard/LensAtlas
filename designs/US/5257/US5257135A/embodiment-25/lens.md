# Zoom lens, 8 elements, 28.8 to 82.5 mm, f/4.1 to 5.8

- lens: US5257135A/embodiment-25
- source: US5257135A
- example: Embodiment 25 in text.md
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

| position | focal length | F-number | d5 | d11 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 4.1 | 0.5 | 8.501 | 7 | 1 | 43.43668 |
| 2 | 50 | 4.9 | 12.466 | 4.48 | 4 | 2 | 52.95612 |
| 3 | 82.5 | 5.8 | 25.977 | 3 | 1 | 3 | 59.93324 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.496 | 1.7 | 1.84666 / 23.82 | element 1 |
| 2 | 51 | 10 | 1.67 / 57.07 | element 2 |
| 3 | 1996.645 | 0.1 | air |  |
| 4 | 31.282 | 4 | 1.7725 / 49.77 | element 3 |
| 5 | 33.687 | d5 | air |  |
| 6 | 25.225 | 2.5 | 1.7725 / 49.77 | element 4, asphere |
| 7 | 11.185 | 8 | air |  |
| 8 | -212.386 | 2 | 1.7725 / 49.77 | element 5, asphere |
| 9 | 16.958 | 1.482 | air | asphere |
| 10 | 39.912 | 2 | 1.80518 / 25.43 | element 6, asphere |
| 11 | -182.946 | d11 | air | asphere |
| 12 | infinity | d12 | air | stop |
| 13 | 15.304 | 8 | 1.4931 / 83.58 | element 7, asphere |
| 14 | -19.147 | d14 | air | asphere |
| 15 | 34.724 | 2.868 | 1.84666 / 23.83 | element 8, asphere |
| 16 | 19.097 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -1.7046E-05 | 0 | 0 | 0 | 0 |
| 8 | 0 | -1.259E-05 | -4.8651E-07 | -1.1668E-09 | 1.0657E-11 | 1.2705E-13 |
| 9 | 0 | 3.1512E-06 | -1.0468E-08 | -9.4901E-11 | -6.6189E-13 | -3.5532E-15 |
| 10 | 0 | 2.7826E-05 | 1.005E-07 | 7.5087E-10 | 1.2803E-12 | -3.7693E-14 |
| 11 | 0 | -2.765E-05 | -2.2315E-07 | -1.8441E-09 | -4.3417E-12 | 3.5357E-14 |
| 13 | 0 | -3.1806E-05 | -1.2051E-07 | -1.0561E-09 | -1.427E-11 | -1.1293E-13 |
| 14 | 0 | 2.2755E-05 | 6.9468E-08 | -1.0667E-09 | -2.6522E-11 | -2.3192E-13 |
| 15 | 0 | -3.133E-05 | -1.1349E-07 | -4.5684E-09 | -1.1513E-11 | 8.7211E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | Embodiment 25 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 25 in text.md |
| f_3 | focal length | position 3 | 82.5 | mm | 0.33 | printed | Embodiment 25 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 2 is printed as "5l.000", with a letter; it is 51.000.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.053 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
