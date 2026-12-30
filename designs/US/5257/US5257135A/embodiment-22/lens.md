# Zoom lens, 6 elements, 36 to 78 mm, f/4.1 to 5.8

- lens: US5257135A/embodiment-22
- source: US5257135A
- example: Embodiment 22 in text.md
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
| 1 | 36 | 4.1 | 4 | 5.129 | 7 | 42.87906 |
| 2 | 50 | 4.9 | 12.908 | 4.121 | 4 | 49.43206 |
| 3 | 78 | 5.8 | 28.995 | 3 | 1 | 56.18897 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.022 | 1.7 | 1.846666 / 23.83 | element 1 |
| 2 | 25.464 | 2 | air | asphere |
| 3 | 29.277 | 8 | 1.671 / 51.73 | element 2, asphere |
| 4 | 79.366 | d4 | air | asphere |
| 5 | -369.615 | 2.5 | 1.7725 / 49.77 | element 3, asphere |
| 6 | 11.289 | 3.938 | air |  |
| 7 | 18.855 | 3 | 1.78472 / 25.75 | element 4, asphere |
| 8 | 30.698 | d8 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | 13.39 | 8 | 1.5168 / 64.2 | element 5, asphere |
| 11 | -23.279 | 1 | air | asphere |
| 12 | 32.005 | 2.868 | 1.84666 / 23.83 | element 6, asphere |
| 13 | 16.512 | d13 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | 2.7231E-06 | 0 | 0 | 0 | 0 |
| 3 | 0 | 2.7378E-06 | 0 | 0 | 0 | 0 |
| 4 | 0 | -1.793E-06 | 0 | 0 | 0 | 0 |
| 5 | 0 | 1.2459E-06 | 0 | 0 | 0 | 0 |
| 7 | 0 | 1.1473E-05 | 8.2346E-08 | -3.9547E-12 | -4.5996E-13 | 1.3712E-15 |
| 8 | 0 | -1.3969E-05 | -5.8404E-08 | -1.1137E-10 | -1.1804E-12 | -2.0446E-14 |
| 10 | 0 | -2.9267E-05 | -1.1504E-07 | -9.5693E-10 | -1.2897E-11 | -1.0886E-13 |
| 11 | 0 | 3.1855E-05 | 5.6476E-08 | -1.5645E-09 | -3.1069E-11 | -2.7784E-13 |
| 12 | 0 | -4.516E-05 | -1.9246E-07 | -5.165E-09 | -1.4756E-11 | 7.3493E-14 |
| 13 | 0 | 1.5193E-06 | 1.35E-08 | 4.8974E-10 | 3.0209E-12 | 1.2523E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Embodiment 22 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 22 in text.md |
| f_3 | focal length | position 3 | 78 | mm | 0.312 | printed | Embodiment 22 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A12 of surface 11 is printed as +0.27784 x 10^-12. With the minus sign, as in the sister
  embodiments, the light meets ten times better, so that is used.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.019 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
