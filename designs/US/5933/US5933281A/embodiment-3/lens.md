# Zoom lens, 19 elements, 8 to 52.5 mm, f/2.89

- lens: US5933281A/embodiment-3
- source: US5933281A
- example: Embodiment 3, TABLE 3 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 8 to 52.5
- f_number: 2.89
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 19 elements and 2
aspheric surfaces. The focal length is 8 to 52.5 mm at f/2.89. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K; here K is the usual conic constant.
- Surface 1 is the frame of the filter; it does not bend light.

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 5.5.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d8 | d16 | d22 | d27 | d34 |
|---|---|---|---|---|---|---|---|
| 1 | 8 | not given | 0.83708 | 15.95351 | 1.54283 | 8.83053 | 25.88278 |
| 2 | 52.5 | 2.89 | 26.82256 | 0.465 | 17.03134 | 1.84893 | 32.86437 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3 | air |  |
| 2 | infinity | 2.5 | 1.5168 / 64.1 | element 1 |
| 3 | infinity | 1.2 | air |  |
| 4 | 77.0938 | 1.5 | 1.860741 / 23.01 | element 2 |
| 5 | 43.2588 | 8.2 | 1.64 / 60.03 | element 3 |
| 6 | -593.146 | 0.1 | air |  |
| 7 | 37.9264 | 5.2092 | 1.748099 / 52.3 | element 4 |
| 8 | 87.3198 | d8 | air |  |
| 9 | 40.9413 | 1.2 | 1.840421 / 43.35 | element 5, asphere |
| 10 | 10.9488 | 6.3054 | air |  |
| 11 | -13.6115 | 1.0107 | 1.840421 / 43.35 | element 6 |
| 12 | 442.1861 | 1.837 | 1.69895 / 30.04 | element 7 |
| 13 | -17.8652 | 0.7754 | air |  |
| 14 | -11.4552 | 1.3317 | 1.840421 / 43.35 | element 8 |
| 15 | 72.7457 | 2.0757 | 1.74 / 28.19 | element 9 |
| 16 | -19.5184 | d16 | air |  |
| 17 | infinity | 3 | air | stop |
| 18 | 29.2483 | 3.0289 | 1.48749 / 70.41 | element 10 |
| 19 | -9.6805 | 1 | 1.772789 / 49.45 | element 11 |
| 20 | -18.4595 | 0.1 | air |  |
| 21 | -48.0813 | 2.103 | 1.48749 / 70.41 | element 12 |
| 22 | -21.6423 | d22 | air |  |
| 23 | -39.6851 | 1 | 1.748099 / 52.3 | element 13 |
| 24 | 21.2904 | 0.1 | air |  |
| 25 | 22.1376 | 3.7124 | 1.6727 / 32.17 | element 14 |
| 26 | -14.5738 | 1 | 1.713 / 53.93 | element 15 |
| 27 | -278.6524 | d27 | air |  |
| 28 | -888.0202 | 2.4857 | 1.51835 / 60.23 | element 16 |
| 29 | -29.8742 | 0.1 | air | asphere |
| 30 | 235.1578 | 1 | 1.860741 / 23.01 | element 17 |
| 31 | 17.8846 | 4.0276 | 1.48749 / 70.41 | element 18 |
| 32 | -40.9855 | 0.4788 | air |  |
| 33 | 20.0878 | 3.1541 | 1.48749 / 70.41 | element 19 |
| 34 | -63.837 | d34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | 2.615E-05 | 3.7392E-08 | -4.5615E-10 | 6.6466E-12 |
| 29 | 0 | -2.2731E-06 | 7.1732E-09 | 8.0831E-10 | -6.4452E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8 | mm | 0.032 | printed | Embodiment 3, TABLE 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 25.88278 | mm | 0.048 | printed | Embodiment 3, TABLE 3 in text.md |
| f_2 | focal length | position 2 | 52.5 | mm | 0.21 | printed | Embodiment 3, TABLE 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 32.86437 | mm | 0.315 | printed | Embodiment 3, TABLE 3 in text.md |
| fg1 | focal length of group 1, surfaces 4 to 8 |  | 54 | mm | 0.1 | printed | TABLE 4 in text.md |
| fg2 | focal length of group 2, surfaces 9 to 16 |  | -8.16 | mm | 0.1 | printed | TABLE 4 in text.md |
| fg3 | focal length of group 3, surfaces 17 to 22 |  | 24.8 | mm | 0.1 | printed | TABLE 4 in text.md |
| fg4 | focal length of group 4, surfaces 23 to 27 |  | -42.25 | mm | 0.1 | printed | TABLE 4 in text.md |
| fg5 | focal length of group 5, surfaces 28 to 34 |  | 23.6 | mm | 0.1 | printed | TABLE 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
