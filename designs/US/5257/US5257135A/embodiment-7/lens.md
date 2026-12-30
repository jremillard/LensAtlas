# Zoom lens, 8 elements, 28.8 to 82.5 mm, f/4.1 to 5.8

- lens: US5257135A/embodiment-7
- source: US5257135A
- example: Embodiment 7 in text.md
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
elements and 10 aspheric surfaces. The focal length is 28.8 to 82.5 mm at f/4.1 to 5.8. The table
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
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d10 | d11 | d17 |
|---|---|---|---|---|---|---|
| 1 | 28.8 | 4.1 | 0.89 | 8.019 | 6 | 41.97621 |
| 2 | 50 | 4.9 | 19.038 | 4.655 | 3.5 | 51.34328 |
| 3 | 82.5 | 5.8 | 35.435 | 3 | 1 | 59.00287 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.778 | 1.7 | 1.84666 / 23.83 | element 1 |
| 2 | 40.44 | 2 | air |  |
| 3 | 40.791 | 15 | 1.671 / 51.73 | element 2 |
| 4 | 426.085 | d4 | air | asphere |
| 5 | 25.827 | 2.5 | 1.7725 / 49.77 | element 3, asphere |
| 6 | 10.215 | 7 | air |  |
| 7 | -349.705 | 2 | 1.7725 / 49.77 | element 4, asphere |
| 8 | 24.658 | 1.6 | air | asphere |
| 9 | 64.525 | 2 | 1.80518 / 25.43 | element 5, asphere |
| 10 | -132.307 | d10 | air | asphere |
| 11 | infinity | d11 | air | stop |
| 12 | 13.586 | 3.5 | 1.5168 / 64.2 | element 6, asphere |
| 13 | 110.242 | 1 | air | asphere |
| 14 | 131.24 | 3.5 | 1.5168 / 64.2 | element 7, asphere |
| 15 | -20.738 | 1 | air |  |
| 16 | 41.365 | 2.868 | 1.84666 / 23.83 | element 8, asphere |
| 17 | 18.627 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 5.7239E-08 | 0 | 0 | 0 |
| 5 | 0 | -2.442E-05 | 0 | 0 | 0 |
| 7 | 0 | -6.723E-06 | -4.7091E-07 | -1.0775E-09 | 1.1603E-11 |
| 8 | 0 | 1.0459E-06 | 1.4173E-08 | 1.135E-10 | 5.7606E-13 |
| 9 | 0 | 3.3383E-05 | 8.3366E-08 | 5.6963E-10 | 1.8951E-14 |
| 10 | 0 | -2.9986E-05 | -1.9254E-07 | -1.6833E-09 | -3.474E-11 |
| 12 | 0 | -2.1525E-05 | -1.6523E-07 | -1.2504E-09 | 2.4548E-13 |
| 13 | 0 | 3.6943E-05 | 8.6997E-08 | -1.4067E-09 | -3.3103E-13 |
| 14 | 0 | -2.7071E-06 | 3.6859E-08 | 2.403E-10 | 5.5078E-13 |
| 16 | 0 | -5.4653E-05 | -1.4525E-07 | -4.4242E-09 | 5.5565E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 82.5 | mm | 0.33 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.051 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
