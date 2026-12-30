# Zoom lens, 18 elements, 7.8 to 52.5 mm, f/2.89

- lens: US5933281A/embodiment-2
- source: US5933281A
- example: Embodiment 2, TABLE 2 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 7.8 to 52.5
- f_number: 2.89
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 18 elements and 2
aspheric surfaces. The focal length is 7.8 to 52.5 mm at f/2.89. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K; here K is the usual conic constant.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 5.5.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d5 | d14 | d20 | d25 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 7.8 | not given | 0.46148 | 10.49817 | 0.04866 | 9.40014 | 24.94325 |
| 2 | 52.5 | 2.89 | 19.55296 | 1.18183 | 21.06623 | 0.80897 | 33.53441 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.7539 | 1.5 | 1.860741 / 23.01 | element 1 |
| 2 | 30.5308 | 12 | 1.603001 / 65.42 | element 2 |
| 3 | 581.6635 | 0.05 | air |  |
| 4 | 27.2253 | 7 | 1.713 / 53.93 | element 3 |
| 5 | 79.3611 | d5 | air |  |
| 6 | 35.3746 | 1 | 1.86994 / 39.82 | element 4, asphere |
| 7 | 8.1163 | 4.3 | air |  |
| 8 | -15.9752 | 1 | 1.796681 / 45.37 | element 5 |
| 9 | 15.0026 | 0.05 | air |  |
| 10 | 12.9949 | 3.7 | 1.740771 / 27.63 | element 6 |
| 11 | -14.3934 | 0.5 | air |  |
| 12 | -12.6887 | 1 | 1.796681 / 45.37 | element 7 |
| 13 | 12.493 | 2 | 1.69895 / 30.04 | element 8 |
| 14 | -102.5225 | d14 | air |  |
| 15 | infinity | 0.7 | air | stop |
| 16 | 28.3613 | 4.2 | 1.54739 / 53.48 | element 9 |
| 17 | -8.5437 | 1 | 1.796681 / 45.37 | element 10 |
| 18 | -21.025 | 0.05 | air |  |
| 19 | -42.2069 | 2.5 | 1.5168 / 64.1 | element 11 |
| 20 | -15.7371 | d20 | air |  |
| 21 | -27.0748 | 0.6 | 1.748099 / 52.3 | element 12 |
| 22 | 45.2285 | 1.8 | air |  |
| 23 | 23.0689 | 1 | 1.772789 / 49.45 | element 13 |
| 24 | 14.0001 | 4 | 1.595071 / 35.51 | element 14 |
| 25 | 57.4489 | d25 | air |  |
| 26 | 25.1038 | 4.5 | 1.49782 / 82.52 | element 15 |
| 27 | -53.7101 | 0.5 | air |  |
| 28 | -106.8877 | 0.8 | 1.740771 / 27.63 | element 16 |
| 29 | 19.8786 | 5.4 | 1.593189 / 67.87 | element 17 |
| 30 | -52.9674 | 0.1 | air |  |
| 31 | 20.6453 | 4.2 | 1.51835 / 60.23 | element 18 |
| 32 | -289.88 | d32 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -7.4055E-06 | 3.842E-07 | -4.2568E-09 | 9.6137E-12 |
| 32 | 0 | 3.478E-05 | 1.3174E-08 | -9.2588E-11 | 4.8068E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.8 | mm | 0.0312 | printed | Embodiment 2, TABLE 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 24.94325 | mm | 0.0468 | printed | Embodiment 2, TABLE 2 in text.md |
| f_2 | focal length | position 2 | 52.5 | mm | 0.21 | printed | Embodiment 2, TABLE 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 33.53441 | mm | 0.315 | printed | Embodiment 2, TABLE 2 in text.md |
| fg1 | focal length of group 1, surfaces 1 to 5 |  | 43.325 | mm | 0.02 | printed | TABLE 4 in text.md |
| fg2 | focal length of group 2, surfaces 6 to 14 |  | -6.123 | mm | 0.02 | printed | TABLE 4 in text.md |
| fg3 | focal length of group 3, surfaces 15 to 20 |  | 21.53 | mm | 0.02 | printed | TABLE 4 in text.md |
| fg4 | focal length of group 4, surfaces 21 to 25 |  | -29.749 | mm | 0.02 | printed | TABLE 4 in text.md |
| fg5 | focal length of group 5, surfaces 26 to 32 |  | 20.853 | mm | 0.02 | printed | TABLE 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
